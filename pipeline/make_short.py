#!/usr/bin/env python3
"""Pocket Paradox — render one vertical Short from an episode script.

Usage:  python3 pipeline/make_short.py episodes/0001-rope-around-earth/script.json

Writes, next to the script:  video.mp4  captions.srt  preview.jpg
Everything here is generated locally: Piper TTS narration (LibriTTS voice,
CC BY 4.0), procedural visuals drawn with Pillow, and synthesized music.
"""
import json, math, os, re, subprocess, sys, wave
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = Path(__file__).resolve().parent.parent
W, H, FPS, SR = 1080, 1920, 30, 44100
VOICE = Path(os.environ.get("PP_VOICE", ROOT / "voices/en-us-libritts-high/en-us-libritts-high.onnx"))
SPEAKER = 72          # the channel's narrator — keep fixed for brand consistency
LENGTH_SCALE = 1.04   # slightly slower than default for clarity
# Preferred narrator: Kokoro (Apache-2.0), far more natural than Piper. Falls back to Piper if missing.
KOKORO_DIR = ROOT / "voices/kokoro"
KOKORO_VOICE = os.environ.get("PP_KOKORO_VOICE", "af_heart")
KOKORO_SPEED = 1.08

# ---------- palette & fonts ----------
BG_TOP, BG_BOT = (14, 18, 38), (32, 16, 52)
INK = (245, 244, 238)
ACCENT = (255, 205, 60)      # gold — answers, highlights
ACCENT2 = (90, 200, 255)     # cyan — diagrams
MUTED = (150, 150, 175)
BAD = (255, 95, 95)
GOOD = (110, 230, 140)


def font(size, weight="Black"):
    for p in (f"/usr/share/fonts/opentype/inter/Inter-{weight}.otf",
              "/usr/share/fonts/opentype/inter/Inter-Bold.otf",
              "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"):
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


# ---------- text helpers ----------
def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= max_w or not cur:
            cur = t
        else:
            lines.append(cur); cur = w
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, text, cy, size=96, color=INK, max_w=920, weight="Black", spacing=1.15, accent=ACCENT, stroke=0):
    """Draw centered wrapped text; supports *gold* emphasis on whole words."""
    fnt = font(size, weight)
    plain = text.replace("*", "")
    lines = wrap(draw, plain, fnt, max_w)
    gold = {w.strip("*.,!?:;").lower() for w in re.findall(r"\*[^*]+\*", text) for w in w.split()}
    lh = int(size * spacing)
    y = cy - lh * len(lines) // 2
    for line in lines:
        x = (W - draw.textlength(line, font=fnt)) / 2
        for i, word in enumerate(line.split()):
            c = accent if word.strip(".,!?:;").lower() in gold else color
            draw.text((x, y), word, font=fnt, fill=c, stroke_width=stroke, stroke_fill=(10, 10, 25, 200))
            x += draw.textlength(word + " ", font=fnt)
        y += lh
    return y


def centered(draw, xy, text, fnt, fill, stroke=0):
    x, y = xy
    draw.text((x - draw.textlength(text, font=fnt) / 2, y), text, font=fnt, fill=fill, stroke_width=stroke, stroke_fill=(10, 10, 25, 200))


# ---------- visuals: each returns an RGBA layer for a given stage ----------
def layer():
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    return img, ImageDraw.Draw(img)


def v_title(p, stage):
    img, d = layer()
    # one element only: the big question (kicker ignored on purpose)
    text_block(d, p["text"], 860, size=p.get("size", 112))
    return img


def v_text(p, stage):
    img, d = layer()
    text_block(d, p["text"], p.get("y", 860), size=p.get("size", 92), color=INK)
    if p.get("sub"):
        text_block(d, p["sub"], p.get("y", 860) + 260, size=54, color=MUTED, weight="SemiBold")
    return img


def v_big(p, stage):
    img, d = layer()
    if p.get("answer_letter"):  # reveal chip: guessers can check A/B/C at a glance (answer rotates, #022 rule)
        txt = f"ANSWER  {p['answer_letter']}"
        f = font(62, "ExtraBold")
        w = d.textlength(txt, font=f)
        d.rounded_rectangle((W / 2 - w / 2 - 40, 410, W / 2 + w / 2 + 40, 505), 46, fill=ACCENT)
        centered(d, (W / 2, 422), txt, f, (20, 20, 40))
    if p.get("above"):
        centered(d, (W / 2, 560), p["above"].upper(), font(50, "Bold"), (225, 225, 240), stroke=4)  # dark outline: readable over bright footage (#017 sun flare)
    # auto-fit: value never wider than 860 px, so it can't touch the edges or hide the footage subject
    sz = p.get("size", 260)
    while sz > 80 and d.textlength(p["value"], font=font(sz)) > 860:
        sz -= 6
    centered(d, (W / 2, 660), p["value"], font(sz), ACCENT, stroke=6)
    if p.get("below"):
        text_block(d, p["below"], 1130, size=64, color=INK, weight="Bold", stroke=4)
    return img


def v_equation(p, stage):
    img, d = layer()
    lines = p["lines"][: stage + 1]
    y = 640 - 80 * (len(p["lines"]) - 1)
    for i, ln in enumerate(lines):
        col = ACCENT if i == len(p["lines"]) - 1 and p.get("gold_last", True) else INK
        centered(d, (W / 2, y), ln, font(p.get("size", 104), "ExtraBold"), col)
        y += int(p.get("size", 104) * 1.6)
    if p.get("note"):
        text_block(d, p["note"], 1250, size=50, color=MUTED, weight="SemiBold")
    return img
v_equation.stages = lambda p: len(p["lines"])


def v_options(p, stage):
    img, d = layer()
    if p.get("question"):
        text_block(d, p["question"], 470, size=70)
    opts = p["options"]
    y0 = 700
    shown = opts if p.get("all", True) else opts[: stage + 1]
    for i, o in enumerate(shown):
        y = y0 + i * 210
        hl = p.get("answer") == i
        box = (110, y, W - 110, y + 170)
        d.rounded_rectangle(box, 36, fill=(10, 12, 30, 190), outline=ACCENT if hl else (255, 255, 255, 90), width=6 if hl else 3)
        d.text((150, y + 42), "ABCD"[i], font=font(76), fill=ACCENT if hl else ACCENT2)
        d.text((260, y + 50), o, font=font(64, "Bold"), fill=INK)
    return img
v_options.stages = lambda p: 1 if p.get("all", True) else len(p["options"])  # all choices at once by default: get them on screen fast


def v_circle(p, stage):
    """A big circle (planet / ball) with an optional floating ring (rope)."""
    img, d = layer()
    cx, cy, r = W / 2, p.get("cy", 900), p.get("r", 330)
    col = tuple(p.get("color", ACCENT2))
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=col + (60,), outline=col, width=8)
    if p.get("label"):
        centered(d, (cx, cy - 55), p["label"], font(p.get("label_size", 80)), INK)
    if p.get("ring") and stage >= 1:
        g = p.get("gap", 40)
        d.ellipse((cx - r - g, cy - r - g, cx + r + g, cy + r + g), outline=ACCENT, width=10)
        if p.get("gap_label"):
            d.line((cx + r, cy, cx + r + g, cy), fill=ACCENT, width=6)
            d.text((cx + r + g - 10, cy + 30), p["gap_label"], font=font(54, "ExtraBold"), fill=ACCENT, anchor="ra")
    elif p.get("tight"):
        d.ellipse((cx - r - 6, cy - r - 6, cx + r + 6, cy + r + 6), outline=ACCENT, width=10)
    if p.get("caption"):
        text_block(d, p["caption"], cy + r + 170, size=60, weight="Bold")
    return img
v_circle.stages = lambda p: 2 if p.get("ring") else 1


def v_compare(p, stage):
    """Side-by-side items, e.g. two circles of very different size, same gap."""
    img, d = layer()
    items = p["items"]
    for i, it in enumerate(items[: stage + 1]):
        cx = W * (i + 0.5) / len(items)
        cy, r = p.get("cy", 780), it.get("r", 200)
        col = tuple(it.get("color", ACCENT2))
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=col + (60,), outline=col, width=7)
        g = it.get("gap", 0)
        if g:
            d.ellipse((cx - r - g, cy - r - g, cx + r + g, cy + r + g), outline=ACCENT, width=8)
        centered(d, (cx, cy + r + g + 50), it["label"], font(58, "ExtraBold"), INK)
        if it.get("value"):
            centered(d, (cx, cy + r + g + 130), it["value"], font(64), ACCENT)
    if p.get("caption"):
        text_block(d, p["caption"], p.get("caption_y", 1330), size=62, weight="Bold")
    return img
v_compare.stages = lambda p: len(p["items"])


def v_grid(p, stage):
    """n dots in a grid; first `hl` highlighted — for counts and odds."""
    img, d = layer()
    n, hl, cols = p["n"], p.get("highlight", 0), p.get("cols", 10)
    rows = math.ceil(n / cols)
    cell = min(880 / cols, 900 / rows)
    x0, y0 = (W - cell * cols) / 2, p.get("y", 520)
    for i in range(n):
        x, y = x0 + (i % cols) * cell, y0 + (i // cols) * cell
        on = i < hl and stage >= 1
        rr = cell * 0.36
        d.ellipse((x + cell / 2 - rr, y + cell / 2 - rr, x + cell / 2 + rr, y + cell / 2 + rr),
                  fill=ACCENT if on else (255, 255, 255, 70))
    if p.get("caption"):
        text_block(d, p["caption"], y0 + rows * cell + 140, size=62, weight="Bold")
    return img
v_grid.stages = lambda p: 2 if p.get("highlight") else 1


def v_bars(p, stage):
    img, d = layer()
    bars = p["bars"]
    mx = max(b["value"] for b in bars) or 1
    step = min(260, (1250 - 90 - 600) / max(1, len(bars) - 1))
    y = 600
    for i, b in enumerate(bars[: stage + 1]):
        wv = 820 * b["value"] / mx
        col = ACCENT if b.get("gold") else ACCENT2
        d.text((130, y - 70), b["label"], font=font(52, "Bold"), fill=INK)
        d.rounded_rectangle((130, y, 130 + max(wv, 30), y + 90), 20, fill=col)
        d.text((150 + max(wv, 30), y + 10), b.get("text", str(b["value"])), font=font(60), fill=col)
        y += step
    return img
v_bars.stages = lambda p: len(p["bars"])


def v_tokens(p, stage):
    """A row/grid of round tokens with short labels: coins (H/T), dice, cards, people."""
    img, d = layer()
    toks = p["tokens"]
    cols = min(len(toks), p.get("cols", 5))
    cell = 880 / cols
    x0, y0 = (W - cell * cols) / 2, p.get("y", 700)
    for i, t in enumerate(toks[: (stage + 1) * cols if p.get("by_row") else len(toks)]):
        x, y = x0 + (i % cols) * cell + cell / 2, y0 + (i // cols) * cell
        r = cell * 0.42
        gold = t.startswith("*")
        lab = t.strip("*")
        d.ellipse((x - r, y - r, x + r, y + r), fill=(ACCENT if gold else ACCENT2) + (230,))
        centered(d, (x, y - r * 0.55), lab, font(int(r * 0.95)), (20, 20, 40))
    if p.get("caption"):
        text_block(d, p["caption"], y0 + math.ceil(len(toks) / cols) * cell + 80, size=62, weight="Bold")
    return img
v_tokens.stages = lambda p: math.ceil(len(p["tokens"]) / min(len(p["tokens"]), p.get("cols", 5))) if p.get("by_row") else 1


def v_countdown(p, stage):
    img, d = layer()
    centered(d, (W / 2, 520), p.get("text", "LOCK IN YOUR GUESS").upper(), font(64, "ExtraBold"), ACCENT2)
    n = p.get("seconds", 3) - stage
    d.ellipse((W / 2 - 230, 700, W / 2 + 230, 1160), fill=(10, 10, 30, 170), outline=ACCENT, width=14)  # dark disc: number stays readable over footage
    centered(d, (W / 2, 760), str(n), font(300), ACCENT)
    return img
v_countdown.stages = lambda p: p.get("seconds", 3)


def v_comment(p, stage):
    """Comment prompt after the reveal: speech bubble + answer chips (A/B/C), the right one in gold."""
    img, d = layer()
    end_card = bool(p.get("next")) or p.get("subscribe", True)
    up = 110 if end_card else 0  # end card: lift everything so captions never cover the subscribe pill
    bx0, by0, bx1, by1 = 110, 520 - (40 if up else 0), W - 110, 900 - (120 if up else 0)
    d.rounded_rectangle((bx0, by0, bx1, by1), 60, fill=(255, 255, 255, 235))
    d.polygon([(W / 2 - 60, by1 - 2), (W / 2 + 40, by1 - 2), (W / 2 - 90, by1 + 110)], fill=(255, 255, 255, 235))
    text_block(d, p.get("text", "Got it right? Comment *YES* or *NO*" if up else "What did you guess?"), (by0 + by1) / 2 - 10, size=p.get("size", 72 if up else 88), color=(20, 20, 40), max_w=760, accent=(200, 40, 70))
    opts = [] if up else p.get("options", [])  # end card stays simple: question, next up, subscribe
    if opts:
        n = len(opts)
        cw = (W - 220 - 30 * (n - 1)) / n
        for i, o in enumerate(opts):
            x = 110 + i * (cw + 30)
            gold = p.get("answer") == i
            d.rounded_rectangle((x, 1110 - 210 * bool(up), x + cw, 1290 - 210 * bool(up)), 34, fill=(ACCENT if gold else (255, 255, 255, 30)),
                                outline=ACCENT if gold else (255, 255, 255, 110), width=4)
            centered(d, (x + cw / 2, 1128 - 210 * bool(up)), "ABCD"[i], font(58), (20, 20, 40) if gold else ACCENT2)
            fs = 46
            while fs > 26 and d.textlength(o, font=font(fs, "Bold")) > cw - 24:
                fs -= 2  # shrink long chip labels so they never spill into the next chip
            centered(d, (x + cw / 2, 1200 - 210 * bool(up)), o, font(fs, "Bold"), (20, 20, 40) if gold else INK)
    if p.get("next"):  # tease the next episode: a reason to subscribe now
        centered(d, (W / 2, 1010), "NEXT UP", font(38, "ExtraBold"), ACCENT2)
        text_block(d, p["next"], 1100, size=50, color=INK, weight="Bold", max_w=900)
    if p.get("subscribe", True):  # red subscribe pill (end card), above the caption zone
        lab = p.get("sub_text", "SUBSCRIBE")
        f = font(44, "ExtraBold")
        tw = d.textlength(lab, font=f)
        d.rounded_rectangle((W / 2 - tw / 2 - 40, 1250, W / 2 + tw / 2 + 40, 1335), 45, fill=(230, 33, 23, 240))
        centered(d, (W / 2, 1267), lab, f, (255, 255, 255))
    elif p.get("sub"):
        text_block(d, p["sub"], 1420, size=56, color=ACCENT, weight="ExtraBold")
    return img
v_comment.stages = lambda p: 1


VISUALS = {k[2:]: v for k, v in globals().items() if k.startswith("v_")}


# ---------- audio ----------
def tts(text):
    if (KOKORO_DIR / "kokoro-v1.0.onnx").exists():
        global _KOKORO
        if "_KOKORO" not in globals():
            from kokoro_onnx import Kokoro
            _KOKORO = Kokoro(str(KOKORO_DIR / "kokoro-v1.0.onnx"), str(KOKORO_DIR / "voices-v1.0.bin"))
        audio, sr = _KOKORO.create(text, voice=KOKORO_VOICE, speed=KOKORO_SPEED, lang="en-us")
        return [np.asarray(audio, np.float32)], sr
    from piper_tts import PiperVoice, SynthesisConfig
    global _VOICE
    if "_VOICE" not in globals():
        _VOICE = PiperVoice.load(str(VOICE))
    cfg = SynthesisConfig(speaker_id=SPEAKER, length_scale=LENGTH_SCALE)
    sents = []  # (audio float32 @22050, sentence text)
    for ch in _VOICE.synthesize(text, cfg):
        sents.append(ch.audio_float_array.astype(np.float32))
    return sents, _VOICE.config.sample_rate


def resample(x, sr_in, sr_out=SR):
    n = int(len(x) * sr_out / sr_in)
    return np.interp(np.linspace(0, len(x) - 1, n), np.arange(len(x)), x).astype(np.float32)


def trim(x, thr=0.01):
    idx = np.where(np.abs(x) > thr)[0]
    if not len(idx):
        return x
    return x[max(0, idx[0] - 400): idx[-1] + 1600]


def split_sentences(text):
    return [s.strip() for s in re.split(r"(?<=[.!?])\s+", text.strip()) if s.strip()]


GLUE = {"point", "a", "an", "the", "of", "and", "to", "per", "than", "over", "about"}
SCALE = {"hundred", "thousand", "million", "billion", "trillion", "quadrillion", "percent", "times"}
NUMW = {"zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten", "eleven", "twelve",
        "thirteen", "fourteen", "fifteen", "sixteen", "seventeen", "eighteen", "nineteen", "twenty", "thirty",
        "forty", "fifty", "sixty", "seventy", "eighty", "ninety", "point"} | SCALE


def caption_chunks(sentence, max_words=3):
    """Short caption chunks. Never breaks inside a spoken number ("one point three | million")
    or right after a filler word, so a chunk can't read as a different claim."""
    words = sentence.split()
    bare = lambda w: re.sub(r"[^a-z]", "", w.lower())
    out, cur = [], []
    for i, w in enumerate(words):
        cur.append(w)
        nxt = bare(words[i + 1]) if i + 1 < len(words) else ""
        punct = re.search(r"[.,!?;:]$", w)
        hold = not punct and ((bare(w) in GLUE and len(cur) < max_words + 2) or (nxt in SCALE and len(cur) < max_words + 3)
                                or (bare(w) in NUMW and nxt in NUMW and len(cur) < max_words + 4))
        if punct or (len(cur) >= max_words and not hold):
            out.append(" ".join(cur)); cur = []
    if cur:
        out.append(" ".join(cur))
    return out


def weight(chunk):
    letters = len(re.sub(r"[^A-Za-z0-9]", "", chunk)) + 2
    return letters + (6 if re.search(r"[.,!?;:]$", chunk) else 0)


def tone(freq, dur, vol=0.3, decay=6.0):
    t = np.arange(int(SR * dur)) / SR
    return (vol * np.sin(2 * np.pi * freq * t) * np.exp(-decay * t)).astype(np.float32)


def music_bed(n, seed):
    """Soft synthesized pad with a gentle pulse: original, royalty-free."""
    rng = np.random.default_rng(seed)
    t = np.arange(n) / SR
    roots = [220.0, 196.0, 174.61, 196.0]
    prog = rng.permutation(len(roots))
    out = np.zeros(n, np.float32)
    bar = 4.0
    for k in range(int(n / SR / bar) + 1):
        a, b = int(k * bar * SR), min(n, int((k + 1) * bar * SR))
        if a >= n:
            break
        tt = t[a:b] - t[a]
        f = roots[prog[k % len(roots)]]
        env = np.minimum(1, tt / 0.8) * np.minimum(1, (bar - tt) / 0.8)
        chord = sum(np.sin(2 * np.pi * f * m * tt) for m in (1, 1.25, 1.5, 2))
        out[a:b] += 0.05 * env * chord
        for beat in range(4):  # soft pulse
            s = a + int(beat * SR)
            if s >= n:
                break
            p = tone(f * 2, 0.5, 0.05, 9)
            e = min(n, s + len(p)); out[s:e] += p[: e - s]
    return out


# ---------- stock footage (Pixabay: free for commercial use, no attribution required) ----------
def pixabay_key():
    k = os.environ.get("PIXABAY_KEY")
    if not k:
        for f in (Path.home() / ".pixabay_key", Path("/home/user/.pixabay_key")):
            if f.exists():
                k = f.read_text().strip()
                break
    return k


def clip_brightness(path):
    """Average luma (0-255) of the first seconds the renderer uses; 255 if it can't be measured."""
    try:
        r = subprocess.run(["ffmpeg", "-ss", "1.5", "-t", "4", "-i", str(path), "-vf",
                            "fps=1,signalstats,metadata=print:key=lavfi.signalstats.YAVG", "-f", "null", "-"],
                           capture_output=True, text=True, timeout=60)
        vals = [float(x.split("=")[1]) for x in r.stderr.split() if x.startswith("lavfi.signalstats.YAVG=")]
        return sum(vals) / len(vals) if vals else 255
    except Exception:
        return 255


def fetch_footage(query, cache_dir, min_dur=4, avoid=None):
    """Download a matching clip (prefers 1080p/720p, at least min_dur seconds). Returns path or None.
    Clips whose Pixabay id is in `avoid` (used earlier in this or any past episode) are skipped."""
    avoid = avoid if avoid is not None else set()
    import urllib.request, urllib.parse
    key = pixabay_key()
    if not key:
        return None
    try:
        url = "https://pixabay.com/api/videos/?" + urllib.parse.urlencode(
            {"key": key, "q": query, "per_page": 20, "safesearch": "true", "order": "popular", "video_type": "film"})
        ua = {"User-Agent": "Mozilla/5.0 (pocket-paradox renderer)"}
        get = lambda u: urllib.request.urlopen(urllib.request.Request(u, headers=ua), timeout=60).read()
        hits = json.loads(get(url))["hits"]
        hits = [h for h in hits if h.get("duration", 0) >= min_dur] or hits
        for h in hits:
            if h["id"] in avoid:
                continue
            for q in ("medium", "large", "small"):
                v = h["videos"].get(q) or {}
                if v.get("url") and v.get("height", 0) >= 540:
                    cache_dir.mkdir(parents=True, exist_ok=True)
                    out = cache_dir / f"pixabay-{h['id']}-{q}.mp4"
                    if not out.exists():
                        out.write_bytes(get(v["url"]))
                    avoid.add(h["id"])
                    if clip_brightness(out) < 58:  # mostly black (e.g. tiny planet in space): reads as an empty screen
                        out.unlink(missing_ok=True)
                        break
                    return out
    except Exception as e:  # never fail a render because of footage
        print(f"footage skipped for {query!r}: {e}", file=sys.stderr)
    return None


class FootageReader:
    """Streams a clip as 1080x1920 frames (cover-crop, looped), darkened for legible overlays."""
    def __init__(self, path):
        self.p = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-stream_loop", "-1", "-ss", "1.5", "-i", str(path),
                                   "-vf", f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps={FPS}",
                                   "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
        y = np.linspace(0, 1, H)[:, None, None]
        # darker at top/bottom (header, captions), lighter in the middle
        self.shade = (0.32 + 0.25 * np.sin(np.pi * y)).astype(np.float32)

    def frame(self):
        buf = self.p.stdout.read(W * H * 3)
        if len(buf) < W * H * 3:
            return None
        f = np.frombuffer(buf, np.uint8).reshape(H, W, 3).astype(np.float32)
        # auto-exposure both ways: bright clips pulled down (text reads), dark clips lifted (subject visible)
        m = float(f[::16, ::16].mean()) + 1
        return np.minimum(f * min(1.8, 100.0 / m), 255) * self.shade

    def close(self):
        self.p.kill()


# ---------- render ----------
def background():
    y = np.linspace(0, 1, H)[:, None, None]
    bg = (np.array(BG_TOP) * (1 - y) + np.array(BG_BOT) * y) * np.ones((1, W, 1))
    img = Image.fromarray(bg.astype(np.uint8))
    d = ImageDraw.Draw(img)
    rng = np.random.default_rng(7)
    for _ in range(90):  # faint star field
        x, yy, r = rng.integers(0, W), rng.integers(0, H), rng.uniform(1, 3)
        d.ellipse((x - r, yy - r, x + r, yy + r), fill=(120, 120, 170))
    return np.asarray(img).astype(np.float32)


def chrome(ep_num):
    img, d = layer()
    centered(d, (W / 2, 160), f"GUESS THE NUMBER  #{ep_num:03d}", font(36, "ExtraBold"), (255, 255, 255, 150))  # one quiet line: series name
    return img


def caption_img(text, active=-1):
    """Caption chunk; the word being spoken (index `active`) is gold and slightly larger."""
    img, d = layer()
    f, fa = font(80, "Black"), font(92, "Black")
    words = text.upper().split()
    lines = wrap(d, " ".join(words), f, 880)
    y = 1490 - 52 * (len(lines) - 1)
    wi = 0
    for ln in lines:
        lw = ln.split()
        widths = [d.textlength(w + " ", font=fa if wi + j == active else f) for j, w in enumerate(lw)]
        x = (W - sum(widths) + d.textlength(" ", font=f)) / 2
        for j, w in enumerate(lw):
            on = wi + j == active
            d.text((x, y - (8 if on else 0)), w, font=fa if on else f, fill=ACCENT if on else (255, 255, 255),
                   stroke_width=10, stroke_fill=(0, 0, 0))
            x += widths[j]
        wi += len(lw)
        y += 100
    return img


def hook_img(text):
    img, d = layer()
    text_block(d, text, 360, size=66, color=ACCENT, max_w=940, weight="Black")
    return img


def zoom(frame, z):
    """Center zoom of a float frame by factor z >= 1 (camera push / pop)."""
    if z <= 1.001:
        return frame
    im = Image.fromarray(frame.clip(0, 255).astype(np.uint8))
    cw, chh = W / z, H / z
    box = ((W - cw) / 2, (H - chh) / 2, (W + cw) / 2, (H + chh) / 2)
    return np.asarray(im.resize((W, H), Image.BILINEAR, box=box)).astype(np.float32)


def to_arr(img):
    a = np.asarray(img).astype(np.float32)
    return a[..., :3], a[..., 3:4] / 255.0


def srt_time(s):
    ms = int(round(s * 1000))
    return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"


def build(script_path):
    script_path = Path(script_path)
    ep = json.loads(script_path.read_text())
    out_dir = script_path.parent
    ep_num = int(ep["id"])

    # Answer-position rule (owner, 2026-12-15: "the answer is always C, the biggest number"):
    # the correct option rotates A/B/C by episode id, and from #020 on it must be marked with "correct".
    if ep_num >= 20:
        want = {0: 1, 1: 2, 2: 0}[ep_num % 3]          # #020 A, #021 B, #022 C, #023 A, ...
        for sc in ep["scenes"]:
            v = sc["visual"]
            if v["type"] == "options" and len(v["options"]) == 3:
                if v.get("correct") != want:
                    sys.exit(f"ANSWER RULE: #{ep_num:03d} needs the correct answer at {'ABC'[want]} "
                             f"(options[{want}]); set visual.correct and reorder or add a decoy (CHANNEL.md).")

    # put the answer letter on the reveal scene
    corr = next((sc["visual"].get("correct") for sc in ep["scenes"] if sc["visual"]["type"] == "options"), None)
    if corr is not None:
        for sc in ep["scenes"]:
            if sc.get("reveal") and sc["visual"]["type"] == "big":
                sc["visual"].setdefault("answer_letter", "ABC"[corr])

    # 1) narration + timeline
    voice = []          # list of float32 arrays @SR
    cursor = 0.15       # small lead-in
    timeline = []       # scenes: (start, end, scene)
    caps = []           # (start, end, text) per chunk, for the .srt
    wcaps = []          # (start, end, chunk_text, active_word_index) per word, for burned-in captions
    sfx = []            # (time, kind)
    for sc in ep["scenes"]:
        start = cursor
        if sc.get("say"):
            for sent in split_sentences(sc["say"]):
                audio_list, sr = tts(sent)
                a = resample(trim(np.concatenate(audio_list)), sr)
                voice.append((cursor, a))
                dur = len(a) / SR
                chunks = caption_chunks(sent)
                allw = [w for c in chunks for w in c.split()]
                tot = sum(weight(w) for w in allw)
                tt = cursor
                for c in chunks:
                    c0 = tt
                    for j, w in enumerate(c.split()):
                        d = dur * weight(w) / tot
                        wcaps.append((tt, tt + d, c, j)); tt += d
                    caps.append((c0, tt, c))
                cursor += dur + 0.05
        if sc["visual"]["type"] == "countdown":
            secs = sc["visual"].get("seconds", 3)
            for k in range(secs):
                sfx.append((cursor + k, "tick"))
            sc["_stage_times"] = [cursor + k for k in range(secs)]
            cursor += secs
            sfx.append((cursor, "reveal"))
        cursor += sc.get("pause_after", 0.1)
        if sc.get("reveal"):
            sfx.append((start, "reveal"))
        timeline.append((start if timeline else 0.0, cursor, sc))
    total = cursor + 0.6
    nframes = int(total * FPS)

    # 2) audio mix
    n = int(total * SR)
    mix = np.zeros(n, np.float32)
    for t0, a in voice:
        s = int(t0 * SR); e = min(n, s + len(a)); mix[s:e] += 0.95 * a[: e - s]
    for t0, kind in sfx:
        s = int(t0 * SR)
        snd = tone(1320, 0.12, 0.25, 30) if kind == "tick" else (tone(880, 1.2, 0.18, 3) + tone(1318.5, 1.2, 0.12, 3))
        e = min(n, s + len(snd)); mix[s:e] += snd[: e - s]
    mix += music_bed(n, ep_num)
    mix /= max(1.0, np.abs(mix).max() / 0.95)
    wav_path = out_dir / "_mix.wav"
    with wave.open(str(wav_path), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((mix * 32767).astype(np.int16).tobytes())

    # 3) captions file
    with open(out_dir / "captions.srt", "w") as f:
        for i, (a, b, c) in enumerate(caps, 1):
            f.write(f"{i}\n{srt_time(a)} --> {srt_time(b)}\n{c}\n\n")

    # 4) frames
    bg = background()
    ch_rgb, ch_a = to_arr(chrome(ep_num))
    layer_cache, cap_cache = {}, {}
    # The title card IS the hook when the video opens on one: never stack a banner on top of it (busy openers lost viewers in <4 s).
    first_is_title = bool(ep["scenes"]) and ep["scenes"][0]["visual"]["type"] == "title"
    hook = to_arr(hook_img(ep["hook"])) if ep.get("hook") and not first_is_title else None
    hook_end = timeline[0][1] if timeline else 0

    def scene_layer(idx, sc, stage):
        key = (idx, stage)
        if key not in layer_cache:
            fn = VISUALS[sc["visual"]["type"]]
            layer_cache[key] = to_arr(fn(sc["visual"], stage))
        return layer_cache[key]

    footage = {}
    # Never repeat a clip: not within this episode, not from any earlier episode.
    used_file = ROOT / "state/footage_used.json"
    used = json.loads(used_file.read_text()) if used_file.exists() else {}
    avoid = {int(i) for k, ids in used.items() if k != ep["id"] for i in ids}
    mine = set()
    for idx, (a, b, sc) in enumerate(timeline):
        q = sc.get("footage")
        if q:
            before = set(avoid)
            fp = None
            for qq in ([q] if isinstance(q, str) else q):  # a list = most specific first, broader fallbacks after
                fp = fetch_footage(qq, out_dir / "_footage", min_dur=min(8, b - a), avoid=avoid)
                if fp:
                    break
            if fp:
                footage[idx] = fp
                mine |= avoid - before
    used[ep["id"]] = sorted(mine)
    used_file.write_text(json.dumps(used, indent=1))
    readers = {}

    tmp_video = out_dir / "_video.mp4"
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
                           "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium",
                           "-crf", "20", "-pix_fmt", "yuv420p", str(tmp_video)], stdin=subprocess.PIPE)
    preview_t = None
    for fi in range(nframes):
        t = fi / FPS
        frame = bg.copy()
        for idx, (a, b, sc) in enumerate(timeline):
            # crossfade: a clip keeps running until the next scene's clip has faded in (no dip to the empty background)
            nxt_footage = idx + 1 < len(timeline) and (idx + 1) in footage
            b2 = timeline[idx + 1][0] + 0.22 if nxt_footage else b
            if a <= t < b2 and idx in footage:
                if idx not in readers:
                    readers[idx] = FootageReader(footage[idx])
                fr = readers[idx].frame()
                if fr is not None:
                    edge = min(1.0, (t - a) / 0.22 if a > 0 else 1.0, 1.0 if nxt_footage else (b - t) / 0.18)
                    frame = frame * (1 - edge) + fr * edge
        for idx, (a, b, sc) in enumerate(timeline):
            if not (a <= t < b):
                continue
            fn = VISUALS[sc["visual"]["type"]]
            nst = fn.stages(sc["visual"]) if hasattr(fn, "stages") else 1
            if "_stage_times" in sc:
                stage = sum(1 for st in sc["_stage_times"] if t >= st) - 1
                stage = max(0, min(nst - 1, stage))
            else:
                span = max(0.01, (b - a) * 0.6)
                stage = min(nst - 1, int((t - a) / span * nst)) if nst > 1 else 0
            rgb, al = scene_layer(idx, sc, stage)
            fade_in = min(1.0, (t - a) / 0.22) if a > 0 else 1.0
            fade_out = min(1.0, max(0.0, (b - t) / 0.18))
            k = fade_in * fade_out
            dy = int((1 - fade_in) * 40)
            if dy:
                rgb, al = np.roll(rgb, dy, axis=0), np.roll(al, dy, axis=0)
            frame = frame * (1 - al * k) + rgb * (al * k)
            if sc.get("reveal") and preview_t is None:
                preview_t = a + 1.0
        # camera: slow push within each scene; reveal scenes "pop" in with a flash
        for a, b, sc in timeline:
            if a <= t < b:
                z = 1.0 + 0.045 * (t - a) / max(0.5, b - a)
                if sc.get("reveal") and t - a < 0.3:
                    z += 0.14 * (1 - (t - a) / 0.3) ** 2
                frame = zoom(frame, z)
                if sc.get("reveal") and t - a < 0.18:
                    frame = frame + np.array([95.0, 75.0, 20.0]) * (1 - (t - a) / 0.18)  # warm gold pop, not a white-out
                break
        if hook is not None and t < hook_end:
            hk = min(1.0, (hook_end - t) / 0.2)
            frame = frame * (1 - hook[1] * hk) + hook[0] * (hook[1] * hk)
        frame = frame * (1 - ch_a) + ch_rgb * ch_a
        for a, b, c, j in wcaps:
            if a <= t < b:
                if (c, j) not in cap_cache:
                    cap_cache[(c, j)] = to_arr(caption_img(c, j))
                rgb, al = cap_cache[(c, j)]
                frame = frame * (1 - al) + rgb * al
                break
        # progress bar: keeps viewers aware the payoff is coming
        pw = int(W * t / total)
        frame[60:72, :pw] = ACCENT
        frame[60:72, pw:] = frame[60:72, pw:] * 0.6 + 40
        ff.stdin.write(frame.clip(0, 255).astype(np.uint8).tobytes())
        if fi == int((preview_t or 1.0) * FPS):
            Image.fromarray(frame.clip(0, 255).astype(np.uint8)).save(out_dir / "preview.jpg", quality=88)
    ff.stdin.close(); ff.wait()
    for r in readers.values():
        r.close()
    import shutil
    shutil.rmtree(out_dir / "_footage", ignore_errors=True)

    # 5) mux + loudness normalize for mobile (-14 LUFS)
    final = out_dir / "video.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(tmp_video), "-i", str(wav_path),
                    "-c:v", "copy", "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", "48000", "-ac", "2",
                    "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart", str(final)], check=True)
    tmp_video.unlink(); wav_path.unlink()
    if total > 25.5:  # the 20-25 s loop target (Popularity checklist item 5): trim the script, not the edit
        print(f"WARNING: {total:.1f} s is over the 25 s target; cut a sentence before shipping", file=sys.stderr)
    print(json.dumps({"video": str(final), "seconds": round(total, 2), "captions": len(caps)}))


if __name__ == "__main__":
    build(sys.argv[1])
