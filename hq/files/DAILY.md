# Daily run: what the scheduled job does every day

The scheduled task starts a fresh Claude session once a day and tells it to follow this file exactly. Everything the channel knows lives in this repository.

## 0. Setup (about 2 minutes)
```bash
bash setup.sh            # installs Piper TTS + downloads the narrator voice into voices/
```
If the file `PAUSED` exists in the repo root, **stop immediately** and do nothing else. That's the pause switch.

## 1. Read the channel's memory
- `CHANNEL.md`: format, title rules, look and sound. Follow them.
- `state/log.json`: every episode so far (id, topic, category, hook type, title, publish time, post id, metrics).
- `state/insights.md`: what the audience data says to do more or less of.
- `state/ideas.md`: backlog.

## 2. Update audience data (Buffer connector)
For every logged episode published in the last 30 days, fetch its latest metrics from Buffer (post metrics: views/impressions, likes, comments, shares) and write them into `state/log.json` under `metrics` with a `metrics_updated` date. If a scheduled post shows as failed in Buffer, note it in the log and mention it in the final summary.

**Sundays:** append a short review to the top of `state/insights.md` (rules in CHANNEL.md → "Learning from the audience").

## 3. Choose today's episode
Pick the idea most likely to perform, based on insights.md once there's enough data; before then, rotate categories. Don't repeat a topic already in the log. You may invent new ideas. Keep the backlog at 10 or more ideas.

## 4. Write the script
Create `episodes/NNNN-slug/script.json` (next id, zero-padded). Copy the structure of `episodes/0001-rope-around-earth/script.json`. Available visual types (see `pipeline/make_short.py`): `title, text, big, equation, options, circle, compare, grid, bars, tokens, countdown`. Use `*word*` for gold emphasis in text. Mark the answer scene `"reveal": true`.
**Check every number with Python before rendering.**

## 5. Render and check
```bash
python3 -W ignore pipeline/make_short.py episodes/NNNN-slug/script.json   # ~3-4 min
```
Then make a contact sheet (ffmpeg `select` + `tile`) and look at it. Fix overlapping text, cut-off words, empty scenes or wrong numbers, then re-render. Duration must be 25–58 s; the 3-2-1 countdown must be present.

## 6. Host the file (public URL for Buffer)
Upload `video.mp4` as an asset on a GitHub release tagged `ep-NNNN` in this repo, named `pocket-paradox-NNNN.mp4`. Confirm the download URL returns HTTP 200 without auth.
Fallback if releases can't be created: commit the MP4 to the `media` branch at `media/pocket-paradox-NNNN.mp4` and use `https://raw.githubusercontent.com/<owner>/pocket-paradox/media/media/pocket-paradox-NNNN.mp4`.
Never commit MP4s to `main`.

## 7. Schedule on YouTube via Buffer
Using the Buffer connector, create a post on the **Pocket Paradox** YouTube channel only (verify the channel name; never post to any other channel):
- type: YouTube **Short**, video = the public URL, title = script `title`, description = script `description`
- category: Education; made for kids: no
- scheduled for **today 17:00 America/New_York** (if that time has passed, the next day at 17:00)
- Buffer free plan: max 2 posts per channel per 24 h; never schedule more than one per day.

## 8. Save and report
Append the episode to `state/log.json` (status `scheduled`, `publish_at`, Buffer post id, video URL), remove the used idea from `ideas.md`, commit to `main` with message `ep NNNN: <title>`, push.
Finish with a 3-line summary: title, publish time, anything that needs the owner's attention.

## If something breaks
Retry a failing step once. If publishing still fails, still commit the script and video, log `status: "failed"` with the reason, and say clearly in the summary what the owner must do. Never spend money or buy credits.
