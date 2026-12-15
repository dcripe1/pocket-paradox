"""Pocket Paradox: build the weekly "Guess the Number" compilation (a regular 16:9 YouTube video).

Usage: python3 pipeline/compile_week.py 0013 0014 ... --week 2 --out episodes/compilations/week-02.mp4

Each Short is placed at the centre over a blurred, darkened copy of itself, with its episode number
on the left. The per-episode end card (NEXT UP / SUBSCRIBE) is trimmed off, and one intro card and one
subscribe outro card wrap the whole video. Landscape and longer than 60 s, so YouTube treats it
as a regular video.
"""
import argparse, json, subprocess, sys, tempfile
from pathlib import Path
from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).parent))
import make_short as m

ROOT = Path(__file__).resolve().parent.parent
W, H = 1920, 1080
END_CARD_S = 5.0  # end card length for episodes with "next" (trimmed); older ones have about 3.5 s of comment card


def card(path, lines, sub=None):
    img = Image.new("RGB", (W, H), (22, 18, 48))
    d = ImageDraw.Draw(img)
    y = H / 2 - 70 * len(lines)
    for text, size, col in lines:
        f = m.font(size)
        d.text(((W - d.textlength(text, font=f)) / 2, y), text, font=f, fill=col)
        y += size * 1.25
    if sub:
        f = m.font(54, "ExtraBold")
        tw = d.textlength(sub, font=f)
        d.rounded_rectangle((W / 2 - tw / 2 - 50, y + 40, W / 2 + tw / 2 + 50, y + 140), 50, fill=(230, 33, 23))
        d.text(((W - tw) / 2, y + 58), sub, font=f, fill=(255, 255, 255))
    img.save(path)


def still_clip(png, seconds, out):
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-loop", "1", "-t", str(seconds), "-i", str(png),
                    "-f", "lavfi", "-t", str(seconds), "-i", f"anullsrc=r={m.SR}:cl=stereo",
                    "-vf", "fps=30,format=yuv420p", "-c:v", "libx264", "-preset", "medium", "-crf", "20",
                    "-c:a", "aac", "-b:a", "160k", "-shortest", str(out)], check=True)


def wrap(text, n):
    lines, cur = [], ""
    for w in text.split():
        if cur and len(cur) + 1 + len(w) > n:
            lines.append(cur); cur = w
        else:
            cur = f"{cur} {w}".strip()
    return lines + [cur] if cur else lines


def duration(p):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)],
                       capture_output=True, text=True, check=True)
    return float(r.stdout.strip())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("ids", nargs="+")
    ap.add_argument("--week", type=int, required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    tmp = Path(tempfile.mkdtemp())
    parts = []
    card(tmp / "intro.png", [(f"GUESS THE NUMBER · WEEK {a.week}", 96, m.ACCENT),
                             (f"{len(a.ids)} questions. Pause and guess each one.", 58, m.INK),
                             ("Keep score: how many did you get right?", 46, (200, 200, 220))])
    still_clip(tmp / "intro.png", 3.5, tmp / "p00.mp4"); parts.append(tmp / "p00.mp4")
    for i, eid in enumerate(a.ids, 1):
        ep = next(ROOT.glob(f"episodes/{eid}-*"))
        src = ep / "video.mp4"
        script = json.loads((ep / "script.json").read_text())
        has_next = bool(script["scenes"][-1]["visual"].get("next"))
        keep = duration(src) - (END_CARD_S if has_next else 3.5)
        label = f"#{i} of {len(a.ids)}"
        title = script["title"].replace("'", "’").replace(":", "\\:")
        fpath = str(m.font(10).path).replace(":", "\\:")
        vf = (f"[0:v]split[a][b];[a]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},boxblur=30:2,"
              f"eq=brightness=-0.25[bg];[b]scale=-2:{H}[fg];[bg][fg]overlay=(W-w)/2:0,"
              f"drawtext=fontfile='{fpath}':text='{label}':x=90:y=120:fontsize=64:fontcolor=0xFFCD3C,"
              + "".join(f"drawtext=fontfile='{fpath}':text='{ln}':x=90:y={210 + 50 * k}:fontsize=38:fontcolor=white@0.85,"
                        for k, ln in enumerate(wrap(title, 24)))
              + "fps=30,format=yuv420p[v]")
        out = tmp / f"p{i:02d}.mp4"
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-t", f"{keep:.2f}", "-i", str(src),
                        "-filter_complex", vf, "-map", "[v]", "-map", "0:a", "-c:v", "libx264", "-preset", "medium",
                        "-crf", "20", "-c:a", "aac", "-b:a", "160k", "-ar", str(m.SR), "-ac", "2",
                        "-af", "afade=t=out:st=%.2f:d=0.3" % (keep - 0.3), str(out)], check=True)
        parts.append(out)
    card(tmp / "outro.png", [("How many did you get?", 96, m.ACCENT),
                             ("Tell me your score in the comments.", 58, m.INK),
                             ("A new Guess the Number Short every day.", 46, (200, 200, 220))], sub="SUBSCRIBE")
    still_clip(tmp / "outro.png", 5, tmp / "p99.mp4"); parts.append(tmp / "p99.mp4")
    lst = tmp / "list.txt"
    lst.write_text("".join(f"file '{p}'\n" for p in parts))
    Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(lst),
                    "-c:v", "libx264", "-preset", "medium", "-crf", "21", "-c:a", "aac", "-b:a", "160k",
                    "-movflags", "+faststart", a.out], check=True)
    print(json.dumps({"video": a.out, "seconds": round(duration(a.out), 1), "episodes": a.ids}))


if __name__ == "__main__":
    main()
