# Daily run: what the scheduled job does on each run

The scheduled task "Pocket Paradox Shorts (runs in setup chat)" wakes the original setup chat **twice a day** (1:37 AM and 1:37 PM New York time). Each run makes ONE episode for the next free posting slot, following this file exactly. Review-only tasks also run in this chat: "Pocket Paradox pre-post review" (7:07 AM and 3:07 PM Central), "Pocket Paradox post check" (10:37 AM and 4:37 PM Central) and "Pocket Paradox end-of-day review" (11:07 PM Central). Everything the channel knows lives in this repository.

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

## 2b. Review calendar (every review ends in at least one concrete improvement)
Channel launch date: **2026-12-07**. Work out the channel's age in days each run. Every review is logged in `state/reviews.md` (date, type, findings, improvement made). Every review must change something: a rule in CHANNEL.md, the idea ranking, the improvement backlog, or the pipeline.

> **Run schedule (saves usage): 3 runs a day.** 12:37 AM CT and 12:37 PM CT video runs (each also does the after-post check of the last slot, the before-post check of the next slot, and the start-of-day plan in the night run), plus the 11:07 PM CT end-of-day review (weekly assessment on Sundays). The separate final-check and post-check runs are paused; do their checks inside the video run. The final-check row below is optional, for manual runs only.

| When | Review | Improvement it must produce |
|---|---|---|
| **Start of day** (the 1:37 AM ET run) | Plan the day: check today's date and trends, look at yesterday's numbers, choose today's two topics so they test different things (e.g. lane A vs lane B). | Write today's plan and the one thing being tested at the top of `state/reviews.md`. |
| **Before posting** (every episode) | Script review (step 4c) and QA scores (step 5). | Fix anything scoring under 4/5 before it ships. |
| **Before posting (final check)** (7:07 AM and 3:07 PM Central, ~1 h before each slot) | Re-watch the queued video next to the previous one with fresh eyes and the latest review findings. | If it can clearly be better in time: re-render, upload as …-vN.mp4, and update both Buffer posts (same time), replacing the queued file so only one version ever posts. Never leave the slot empty. |
| **After posting** (every run, for episodes 12–48 h old) | Views, likes, comments, shares vs channel median, per platform. Likely reason it over- or under-performed. | Top-25% episodes: add hook and topic type to "Working". Bottom-25%: add the likely cause to "Do less". |
| **End of day** (11:07 PM Central review run, no new episode) | Today's two episodes vs each other and vs the channel. Did today's test give an answer? | Update "Do more / Do less / Test next" and re-rank `state/ideas.md` for tomorrow. Make one pipeline or style improvement if a clear one shows up. |
| **End of week** (Sunday's end-of-day review) | Weekly assessment: rank every episode, compare topic lanes, hooks, length and footage use per platform. Trend scan with web search for next week. | Write **next week's plan** at the top of `state/insights.md` (topic mix, hook styles to use, 1–2 format tests, the top 3 fixes to make first) so Monday's first video starts the week improved. Add 5+ trend-based ideas and change at least one channel rule. |
| **End of week 2** (age 14 days) | First real trend line: which lane and hook style win on each platform? Is YouTube or TikTok responding better? | Decide the topic mix for the next 2 weeks (e.g. 60/40), and adjust posting times if one slot clearly wins. |
| **End of week 3** (age 21 days) | Check that the week-2 decisions worked. Look for format fatigue (falling retention or comments). | Refresh one format element (hook style, countdown look, ending, length) and A/B test it for a week. |
| **End of month** (last day of each month, end-of-day review) | Monthly report: growth per platform, best and worst 3 episodes, what changed and whether it helped. | Set next month's 3 priorities at the top of `state/insights.md`, and give the owner a short headline of the report in the run summary. |

> **Slots (updated 2026-12-15, pm):** **YouTube: ONE post per day** (Buffer/YouTube now cap this channel at 1 per 24 h; #017 failed at 2 a day). YouTube time **morning, from 10:00 CT** (owner: 5 PM is too late; moved 2026-12-15): due = previous YouTube sentAt (or dueAt if not sent yet) + 24 h 10 min, rounded up to the next 5 min, never before 10:00. When it drifts past 11:30, reset to 10:00 by leaving one gap day (pick the Sunday compilation day only if unavoidable). TikTok: **10:00 / 19:00 CT** (decided at the 2026-12-20 weekly review: the time test showed topic matters far more than slot).
> - Production stays 2 episodes a day for TikTok. Each day the episode with the higher pop_score gets the YouTube slot ("A"); the other is TikTok-only ("B"). Keep YouTube in id order with up to 3 YouTube posts queued ahead. The episode named in state/next_up.md always gets YouTube (it was promised on screen); other new episodes are TikTok-only when YouTube already has 3 queued. Log `youtube: "skipped (TikTok-only)"` for B episodes.
> - The end-card "Next up" always teases the topic in state/next_up.md, which is the next YouTube (A) episode, so the promise holds on both platforms. B episodes pick their own topic from ideas.md and also tease next_up.md.
> - **Retry 2/day:** owner phone-verified the YouTube channel 2026-12-15 (Buffer still said max 1 right after). Each run, try edit_post on #017 YouTube (6b1f6e66bee0e9daae1fb7ac) to a 11:00 CT slot on a day that already has a 17:45 post. If Buffer accepts it, YouTube is back to 2/day (11:00 + 17:45, 24 h rule): update this note, make every episode YouTube again and tell the owner.
> - **Slot strength (EOD 2026-12-18):** TikTok 10:00 is ahead of 19:00 by about 5× so far (718/181 vs 84/88). When a run fills both TikTok slots of one day, the higher-pop_score episode (or the sports/seasonal B episode) takes 10:00. (The 16:00 fallback was dropped at the 12-20 weekly review: soccer got 223 at 19:00.)
> - **YouTube via Buffer is FAILING (since Dec 29):** every YouTube post since Dec 29 errored with the "daily posting limit" message, even 24 h+ apart. Free Buffer users report YouTube auto-publishing is off on the Free plan. Do NOT retry failed YouTube posts and do NOT load new YouTube posts into Buffer. The grow thread will place them through Relay once dc signs in. Keep all media files (0033, 0034, 0035, 0038, 0040) on the media branch. TikTok still works.
> - **Game link (dc said yes 12-29):** in every new YouTube description, put `Play today's question: https://dcripe1.github.io/pocket-paradox/guess-it/` on its own line just above the hashtags. Not in TikTok captions.
> - **Drawn 15 s style (grow-thread coordinator, 12-29, not yet the owner's own yes):** new daily videos use the drawn quiz style from the private shorts-engine repo (campus/quiz_video.py). Never copy that code into this public repo. If it can't be reached, keep our 15 s format and send the thread the checked question, choices, answer and source. Track views and watch time per platform. If the first drawn YouTube Shorts do worse than our older ones, YouTube goes back.
> - **Backlog first (EOD 12-28):** if any rendered episode has no Buffer post, the run only schedules (no new episode) until the backlog is clear.
> - **Order of work (EOD 12-27):** approval prompts keep stopping Buffer creates mid-run. So each run first renders and hosts its episode (no Buffer calls needed), then does Buffer creates one at a time, writing state after each success.
> - **15-SECOND FORMAT (End of week 3, 12-26): applies to every new episode.** The project thread's 15 s test got 790 TikTok views / 9.7 s average watch vs our median 120 / 4–5 s. Script: scene 1 hook (≤ 8 words, ≤ 2 s), scene 2 options (≤ 3 s, spoken short: "Ten? Fifty? A hundred?"), scene 3 countdown seconds 1, scene 4 reveal landing at 7–9 s, scene 5 one twist (optional, ≤ 3 s), end card ≤ 3 s. Total 14–16 s; if a render runs over 16.5 s, cut the twist. Supersedes the 12-24 "18–20 s" rule.
> - **TikTok sports-first (EOD 12-25):** for our 19:00 TikTok slots Dec 26 – Jan 14, 2 of every 3 TikTok-only B episodes are sports (check Pixabay footage depth first; tennis, soccer, basketball and running have plenty, hockey has none). A still opener (sky, windmill, landscape) is not allowed on TikTok.
> - **YouTube length rule (EOD 12-24):** YouTube views fell to 61–146 for 25 s Shorts (vs 400–1,000 before). New episodes: 18–20 s total, reveal before 10 s (cut the second big-number scene if needed). After 3 days of the project thread's 15 s test, compare its YouTube views with ours and adopt the winner.
> - **TikTok hold rule (EOD 12-22):** if the last 3 TikToks all averaged under 4.5 s watched, the next TikTok-only B episode must be a sports or people-in-motion topic, its spoken hook at most 8 words, and its first clip must show movement in the first second (a still landscape or sky opener is not allowed). Check `averageTimeWatched` in list_posts metrics at the start of every run.
> - **Topic mix Dec 22 – Jan 4 (End of week 2 decision):** YouTube A = 50% TIME-SCALE / 50% physical-object or BROAD; TikTok B = 50% sports / 30% holiday-trend / 20% evergreen. If the owner asks to "post now" between midnight and 7 AM CT, post YouTube now but hold TikTok until 7 AM (TikTok night posts underperform).
> - #017 (billion stack) is TikTok-only after its YouTube post failed; it is still in the Sunday compilation.
> - **Sunday = weekly compilation** in the YouTube slot (it is the day's 1 YouTube post) and the TikTok 19:00 slot: run `python3 -W ignore pipeline/compile_week.py <the last 7 published-or-queued episode ids> --week N --out episodes/compilations/week-NN.mp4`, check a contact sheet, host it as `pocket-paradox-week-NN.mp4`, schedule it (YouTube metadata type `regularVideo`, categoryId 27; TikTok as usual). Then continue with the next Short.

> **Queue cushion (owner must never step in):** keep 3 future slots filled on both channels. Runs can start hours late after worker restarts; a full queue means posting never depends on a run being on time. Under 2 slots filled → make 2 episodes this run. New episodes go into the next empty slot after the last queued one.

> **YouTube limit (now 1 per 24 h, see Slots; older note follows) (added 2026-12-11, after #010 failed on YouTube):** Buffer allows at most 2 YouTube posts in any rolling 24 h, counted from the time each post was actually SENT (usually 1–4 min after its slot). So a YouTube post must be scheduled at least **24 h + 10 min after the sentAt of the YouTube post two before it**. Use the 10:00/16:00 slot if that is late enough, otherwise the first :15/:30/:45 after it. TikTok keeps the plain 10:00/16:00 slots. Every run checks for posts with status `error`; if one says "daily posting limit", re-post it with shareNow as soon as the window allows and push the later YouTube posts back so they clear it.

> **Media cleanup rule (2026-12-17):** before removing any file from the media branch, list scheduled Buffer posts on BOTH channels and keep every file whose URL a scheduled post still uses (YouTube now runs days behind TikTok).

> **Restart safety:** the worker can restart mid-run. Schedule the post in Buffer straight after hosting the MP4 (step 6 → 7), and push the episode folder right away; write reviews afterwards. **Owner preference:** if a slot was missed and the video is ready, post it right away (shareNow) instead of waiting for the next slot, as long as Buffer's 2-per-24h limit allows. Then schedule the next video for the next slot the limit allows. If a run finds a rendered but unscheduled episode (video.mp4 present, no Buffer ids in log.json), schedule it first instead of making a new one.

## 3a. Learn from the previous video (required, every episode)
Before choosing today's topic, study the **most recent episode**:
1. Re-watch it: make a contact sheet of ~10 frames from its `video.mp4` (re-download from the media branch if needed), reread its script and its QA scores in `state/reviews.md`.
2. Check its early numbers and comments (Buffer, both platforms), if it has been live for a few hours.
3. Write a **"Previous video critique"** entry in `state/reviews.md`: the 3 weakest moments (e.g. slow first 3 s, footage didn't match the line, caption covered the diagram, explanation too long, reveal not surprising, weak ending), and 1 thing that worked and must be kept.
4. Turn the 3 weaknesses into **3 concrete fixes for this episode**, written down before you start the script. At least one fix should change the pipeline or a CHANNEL.md rule, so it carries over to every future video, not just this one.
5. **Lessons, not copies.** The fixes are about craft (hook, pacing, visuals, captions, sound). The new video must have a different topic, script, hook, title and footage from every earlier episode. Never remake or repost an old video.
6. After rendering (step 5), confirm each fix landed by comparing the new contact sheet with the previous one. The new episode's QA total must be **higher** than the previous one's, with no category lower. If not, fix and re-render once.
Keep a running scorecard table in `state/reviews.md` (episode, QA total, views at 24 h, main fix applied) so the trend is visible.

## 3. Choose today's episode
**First read `state/next_up.md`:** the previous video promised that topic on screen, so make it (unless it fails the fact check; then pick the closest idea and note why). Then choose the topic after it and write it into `next_up.md` and this episode's end card (`"next"`).
Pick the idea most likely to perform, based on insights.md once there's enough data; before then, rotate categories. Don't repeat a topic already in the log. You may invent new ideas. Keep the backlog at 10 or more ideas.

## 4. Write the script
Create `episodes/NNNN-slug/script.json` (next id, zero-padded). Copy the structure of `episodes/0001-rope-around-earth/script.json`. Available visual types (see `pipeline/make_short.py`): `title, text, big, equation, options, circle, compare, grid, bars, tokens, countdown`. Use `*word*` for gold emphasis in text. Mark the answer scene `"reveal": true`. Set `hook` (short on-screen question) and add `"footage"` search terms to 3–5 real-world scenes (see CHANNEL.md, "Real footage").
**Check every number with Python before rendering.**
**Countdown footage (added 2026-12-13):** give the countdown scene a bright, on-topic clip too; never 3 s of an empty card. The opener clip must show the subject itself (check the frame at 0.5 s).
**Preview footage before rendering (added 2026-12-11):** for each footage scene, fetch the candidate clips and look at two frames of each (0.5 s and 3 s) in a single strip; put the query that returned the right clip first. One look saves a 4-minute re-render. One-word or ambiguous queries (string, cans, solar system) return the wrong thing.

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
`create_post`: schedulingType `automatic`, mode `customScheduled`, text = script `tiktok_caption` (one punchy line that restates the hook + "Guess before the countdown 👇" + 4–5 hashtags such as #math #puzzle #paradox #brainteaser #mathtok; no #Shorts), same video asset, metadata.tiktok = {title, isAiGenerated: false}. Owner decision 2026-12-15: no AI label (real stock footage + TTS narrator, like TikTok's own text-to-speech). If an episode ever uses AI-generated realistic people or scenes, set isAiGenerated true for that one.
If one platform fails, still schedule the other and report the failure.
Free plan: max 10 scheduled posts across the account and 2 per channel per 24 h. Two slots a day uses the free plan's full allowance (2 posts per channel per 24 h): never add a third. If Buffer rejects a post for a limit, log it and report it; don't retry at another time the same day.

## 8. Save and report
Mark episodes whose Buffer posts are now `sent` as `published` (store the YouTube link if Buffer returns it). Append the new episode to `state/log.json` (status `scheduled`, `publish_at`, Buffer post ids for YouTube and TikTok, video URL), remove the used idea from `ideas.md`, commit to `main` with message `ep NNNN: <title>`, push.
Finish with a 3-line summary: title, publish time, anything that needs the owner's attention.

## If something breaks
Retry a failing step once. If publishing still fails, still commit the script and video, log `status: "failed"` with the reason, and say clearly in the summary what the owner must do. Never spend money or buy credits.
