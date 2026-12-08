# Daily run: what the scheduled job does on each run

The scheduled task "Pocket Paradox Shorts (runs in setup chat)" wakes the original setup chat **twice a day** (1:37 AM and 1:37 PM New York time). Each run makes ONE episode for the next free posting slot, following this file exactly. Everything the channel knows lives in this repository.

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
For every logged episode published in the last 30 days, fetch its latest metrics from Buffer for both YouTube and TikTok (store them separately) (post metrics: views/impressions, likes, comments, shares) and write them into `state/log.json` under `metrics` with a `metrics_updated` date. If a scheduled post shows as failed in Buffer, note it in the log and mention it in the final summary.

**Sundays:** append a short review to the top of `state/insights.md` (rules in CHANNEL.md → "Learning from the audience").

## 2b. Post-launch check (every run)
For each episode published 12–48 h ago, record its views, likes, comments and shares per platform, and compare with the channel median so far. Write one line per episode in `state/reviews.md`: above/below median, and the most likely reason (hook, topic, length, footage). Episodes in the top 25% get their hook and topic type added to `state/insights.md` under "Working".

## 2c. Scheduled deep reviews
- **Wednesday and Sunday (first run of the day):** review the last 3–4 days. Rank episodes by views per platform and engagement rate ((likes+comments+shares)/views). Compare topic lanes, hook styles, length and footage use. Update the "Do more / Do less / Test next" lists at the top of `state/insights.md`, and re-rank `state/ideas.md` and `state/improvements.md` to match.
- **Sunday also: trend scan.** Use web search to find what's trending this week (holidays, events, viral topics, Shorts and TikTok formats) and add 5+ fresh ideas tied to it.
- **First run of each month: strategy review.** Look at the whole month: growth per platform, best and worst 3 episodes, whether to change posting times, length or the topic mix. Write a short monthly report at the top of `state/insights.md`, and include its headline in the run summary for the owner.

## 3. Choose today's episode
Pick the idea most likely to perform, based on insights.md once there's enough data; before then, rotate categories. Don't repeat a topic already in the log. You may invent new ideas. Keep the backlog at 10 or more ideas.

## 4. Write the script
Create `episodes/NNNN-slug/script.json` (next id, zero-padded). Copy the structure of `episodes/0001-rope-around-earth/script.json`. Available visual types (see `pipeline/make_short.py`): `title, text, big, equation, options, circle, compare, grid, bars, tokens, countdown`. Use `*word*` for gold emphasis in text. Mark the answer scene `"reveal": true`. Set `hook` (short on-screen question) and add `"footage"` search terms to 3–5 real-world scenes (see CHANNEL.md, "Real footage").
**Check every number with Python before rendering.**

## 4b. Improve the show (every run)
Read `state/improvements.md`. Make exactly **one** improvement this run, chosen in this order:
1. A problem you spot in the latest contact sheets or that the audience data points to (e.g. low watch-through means a weaker hook; few comments means a weaker guess prompt).
2. Otherwise the top unchecked item in the backlog.
Kinds of improvement: a sharper writing rule in CHANNEL.md, a new or better visual type, smoother animation, better caption timing or style, better sound design, tighter pacing. Keep the brand constants (name, narrator voice, countdown, colour palette) unless the Sunday review decided to change them.
Guardrails: make the change small enough to finish and test in this run. Render today's episode with it and check the contact sheet. If the render fails or looks worse, revert the change (`git checkout -- pipeline/`) and render without it. Never ship a broken video to keep an improvement.
Log it: tick or add the item in `state/improvements.md` with the date, episode number and one line on what changed. Commit pipeline changes in the same push.

## 4c. Script review (before rendering)
- Write **3 different hooks** for the idea, then pick the one a stranger is least likely to scroll past. Save the losers in `state/hook_bank.md` for future A/B tests.
- Read the script as a bored 16-year-old would: cut any sentence that's a lesson, a definition or a repeat. Target 28–45 s.
- Check the title answers exactly what the video shows, and that the twist line is something people would send to a friend.
- Re-run every number in Python. If anything can't be verified, change the topic.

## 5. Render and check
```bash
python3 -W ignore pipeline/make_short.py episodes/NNNN-slug/script.json   # ~3-4 min
```
Then make a contact sheet (ffmpeg `select` + `tile`) and look at it. Fix overlapping text, cut-off words, empty scenes or wrong numbers, then re-render. Duration must be 25–58 s; the 3-2-1 countdown must be present.
Then score the video in `state/reviews.md` (1–5 each): hook in the first 2 s, visual variety (footage / motion every 2–3 s), caption readability, pacing, payoff strength, title honesty, trend fit. Below 4 on any item: fix it and re-render once. Log the scores and what you fixed.


## 6. Host the file (public URL for Buffer)
GitHub releases are NOT available to these sessions (HTTP 403), so videos live on the `media` branch:
```bash
git clone --depth 1 --branch media https://github.com/dcripe1/pocket-paradox /tmp/pp-media
cp episodes/NNNN-slug/video.mp4 /tmp/pp-media/media/pocket-paradox-NNNN.mp4
# housekeeping: delete media files of episodes whose log status is "published" (Buffer already uploaded them)
cd /tmp/pp-media && git add -A && git commit -m "media: episode NNNN" && git push origin media
```
URL: `https://raw.githubusercontent.com/dcripe1/pocket-paradox/media/media/pocket-paradox-NNNN.mp4`
Confirm it returns HTTP 200 and the same sha256 as the local file. Never commit MP4s to `main`.

## 7. Schedule on YouTube via Buffer
Buffer: organization "My organization" (id `6b157a18e16413a1c11a402c`), YouTube channel **Pocket Paradox** (channel id `6b157a505ead0a865d335859`). Use only this channel; confirm with `list_channels` that the id is still named Pocket Paradox, YouTube.
Posting slots: **11:00 and 17:00 America/New_York** every day (10:00 and 16:00 Central; Buffer's account timezone is America/Chicago, so build `dueAt` with the right offset). Use the earliest slot at least 8 hours from now that has no Pocket Paradox post yet on that channel (`list_posts` with status scheduled/sent). Never put two episodes in the same slot.
`create_post`: schedulingType `automatic`, mode `customScheduled`, `dueAt`, text = script `description`, assets = [{video: {url, metadata: {title}}}], metadata.youtube = {type: "short", title, categoryId: "27", privacy: "public", madeForKids: false, notifySubscribers: true}. See episode 0001's entry in `state/log.json` for a working example.
**Also post the same video to TikTok** (channel **pocketparadoxx**, id `6b163ea55ead0a865d3ed267`, service tiktok) at the same `dueAt`:
`create_post`: schedulingType `automatic`, mode `customScheduled`, text = script `tiktok_caption` (one punchy line that restates the hook + "Guess before the countdown 👇" + 4–5 hashtags such as #math #puzzle #paradox #brainteaser #mathtok; no #Shorts), same video asset, metadata.tiktok = {title, isAiGenerated: true}. Always keep isAiGenerated true (synthetic narration).
If one platform fails, still schedule the other and report the failure.
Free plan: max 10 scheduled posts across the account and 2 per channel per 24 h. Two slots a day uses the free plan's full allowance (2 posts per channel per 24 h): never add a third. If Buffer rejects a post for a limit, log it and report it; don't retry at another time the same day.

## 8. Save and report
Mark episodes whose Buffer posts are now `sent` as `published` (store the YouTube link if Buffer returns it). Append the new episode to `state/log.json` (status `scheduled`, `publish_at`, Buffer post ids for YouTube and TikTok, video URL), remove the used idea from `ideas.md`, commit to `main` with message `ep NNNN: <title>`, push.
Finish with a 3-line summary: title, publish time, anything that needs the owner's attention.

## If something breaks
Retry a failing step once. If publishing still fails, still commit the script and video, log `status: "failed"` with the reason, and say clearly in the summary what the owner must do. Never spend money or buy credits.
