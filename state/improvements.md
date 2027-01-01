# Improvement backlog

Each run ships ONE improvement (see DAILY.md step 4b), tested on that day's episode. Tick items when done, with the date and episode number. Add new ideas whenever you notice something. The Sunday review re-ranks this list using audience data.

## Next up (highest expected impact first)
- [ ] Motion in diagrams: animate the key change (e.g. the rope ring growing outward, bars filling, dots lighting up one by one) instead of fading in finished images.

- [ ] New visual types: number line, clock, coins flipping, dice rolling, people icons, calendar grid.
- [ ] Pacing pass: target 35–45 s; cut any sentence that doesn't move toward the answer.
- [ ] Music: vary the chord progression per category so episodes don't sound identical.
- [ ] Render speed: precompute and cache layers more aggressively (currently about 3.5 min per episode).

## Done
- [x] 2026-12-14 · #019: honest-range rule for disputed numbers; "why" twist as the final fact.
- [x] 2026-12-14 · #018: outlined text on big-number scenes; footage behind the end card.
- [x] 2026-12-14 · subscriber push: subscribe pill, next-up tease, series name; queued #015–#017 re-rendered as v2.
- [x] 2026-12-14 · #017: footage crossfade (no dip to empty background between scenes); over-25 s render warning.
- [x] 2026-12-13 · #016: clip brightness floor 45→58; countdown disc lets footage run under the countdown.
- [x] 2026-12-13 · weekly review: seasonal topic rule; TikTok caption test (question + max 3 hashtags) queued for week 2.
- [x] 2026-12-12 · #015: gold-tint reveal pop instead of white flash; captions keep compound number words together.
- [x] 2026-12-12 · #014: footage preview strip used before rendering; first-render ship.
- [x] 2026-12-11 · #013: captions never split a spoken number; footage preview strip before rendering (DAILY.md).
- [x] 2026-12-11 · #012: footage fetch skips near-black clips (brightness < 45).
- [x] 2026-12-10 · #009: footage auto-exposure lifts dark clips; `big` auto-fit width; loop ending (last line trails into the opening).
- [x] 2026-12-09 · #005: `options` shows all choices at once by default (get choices on screen by ~3 s).
- [x] 2026-12-08 EOD: no hook banner/kicker over a title opener; title text larger (112). From TikTok avg-watch drop.
- [x] 2026-12-08 · #004: footage never repeats (per episode and across episodes); comment bubble centred with chips shown at once.
- [x] 2026-12-08 · #003: `comment` visual (speech bubble + A/B/C chips) as the closing scene; `bars` auto-fit above captions; text_block accent colour option.
- [x] 2026-12-08 · from #003: real stock footage behind scenes (Pixabay, filmed clips only, auto-darkened, skips fade-in).
- [x] 2026-12-07 · from #003: natural Kokoro narrator, hook banner, word-by-word gold captions, slow camera push, reveal zoom-pop + flash, tighter pacing (~37 s vs 43 s).
- [x] 2026-12-06 · #001: clean scene transitions (no ghosting), compare layout fixed, music guard.

## Growth plan (2026-12-15, owner: "do everything")
- [x] Weekly compilation tool `pipeline/compile_week.py` (16:9, end cards trimmed, intro and outro, tested on #015–#017, 69.6 s). First real one: Sun Dec 20, 16:00 (TikTok 19:00).
- [x] Winner-style topic list in ideas.md (trillion seconds, soda cans in a pool, counting to a million, ...).
- [x] Opener A/B rule (odd ids = question, even ids = setup line + question); log `hook_style`.
- [x] Default end-card question: "Got it right? Comment YES or NO" (an easy one-word comment).
- [x] TikTok time test Dec 16–22: second slot moved to 19:00 CT.
- [x] Scheduled-run instructions updated to follow all of the above.

## 2026-12-15 midday
- [x] YouTube 1/day (platform limit); A/B episode split in DAILY.md "Slots".
- [x] TikTok isAiGenerated false (owner request).
- [x] End-card bubble size 72 (YES/NO fits on one line).
- [x] Answer-position rule (owner): correct option rotates A/B/C by id, enforced in make_short.py; bigger decoys. #020 (answer A) and #021 (answer B) re-rendered as v2 and swapped into all 4 queued posts.
- [x] Topic bar + BROAD & UNIQUE bank (owner: questions were lame). #021 v3 now teases 'How much does a cloud weigh?' instead of soda cans; end card over clouds.
- [x] EOD 12-15: seasonal split (TikTok B = holiday/trend until Dec 25) + seasonal idea bank.
- [x] ANSWER-letter chip on reveals (make_short.py). Pixabay 429 → wait and retry (send_later 30 min) instead of failing the run.
- [x] EOD 12-16: 'no weak opener' rule (change topic rather than ship a stock-gap hook).
- [x] Media cleanup rule: never git rm a file a scheduled post still references (YouTube lags TikTok by days).
- [x] EOD 12-17: Sports & famous-figure lane for the TikTok B slot (NFL 716 views / 9.4 s = best TikTok ever); sports idea bank ranked first for B on non-seasonal days.
- [x] 12-18: footage-first topic check: preview the footage BEFORE finishing the script; the fastball idea was swapped for soccer because Pixabay has no pitcher clip (no weak opener). Trimmed #025 from 25.7 to 25.1 s.
- [x] (rule applied from #027) Next-up text on the end card wraps to 2 lines over 34 characters: keep `next` at 34 characters or fewer, or shrink the font automatically (pipeline).
- [x] EOD 12-18: slot-strength rule in DAILY.md: the stronger episode takes TikTok 10:00 (10:00 ≈ 5× 19:00 so far); a 19:00 → 16:00 fallback from Dec 23 if the evening stays under 100 views.
- [x] EOD 12-19: YouTube A-slot priority rule (time-scale every other A; 'your lifetime' totals retired from YouTube) + a TIME-SCALE bank of 6 ideas.
- [x] Weekly review 12-20: TikTok slots fixed at 10:00/19:00; holiday lane switches to New Year on Dec 26; NEW YEAR bank (6 ideas); next week plan in insights.md.
- [ ] Pipeline: warn when the title wraps past 3 lines (#029 wrapped to 4).
- [ ] Pipeline: detect letterboxed clips (black bars) in preview; #030's opener had a black band at the bottom.
- [x] End of week 2 (12-21): topic mix decided for Dec 22 – Jan 4 (DAILY.md); TikTok night-post rule (hold TikTok until 7 AM CT).
- [ ] Pixabay CDN 429 (12-22): make fewer downloads per run (preview no more than 1 query per scene, reuse the preview files for the render) and honor Retry-After; never get around the limit.
- [x] End-card clip must match the NEXT topic (12-22).
- [x] TikTok hold rule (EOD 12-22): 3 posts in a row under 4.5 s → next B is sports/motion, hook ≤ 8 words, moving first clip.
- [ ] Make the render log the first clip's motion (frame difference in the first 1 s) and warn when it is nearly still.
- [ ] prev.py should write its final queries into script.json, so the render uses the clips that were previewed (12-24, missed twice).
- [x] Check Pixabay footage depth before scripting a sports topic (hockey had none, 12-24).
- [ ] Buffer caps each channel at 10 scheduled posts (12-24). The queue can't run more than about 10 posts ahead, so check the count before making episodes.
- [ ] When the CDN rate-limits, the render should use preview clips already in _footage without calling the search API.
- [x] YouTube length rule (EOD 12-24): 18–20 s, reveal before 10 s.
- [ ] Add a duration check in make_short.py: warn when a YouTube episode is over 20 s or the reveal starts after 10 s.
- [x] TikTok sports-first for Dec 26–Jan 14 19:00 slots; no still openers (EOD 12-25).
- [ ] Seasonal episodes must be scheduled at least a day early. #039 Christmas was made the day before and never posted.
- [x] 15-second format adopted for all new episodes (End of week 3).
- [ ] make_short.py: add a `--max 16.5` check that fails the render and names the scene to cut.
- [x] Run order: render and host first, then do Buffer creates one at a time and save state after each (EOD 12-27).
- [x] No new episodes while finished ones are unscheduled (EOD 12-28).
- [x] Stop YouTube creates in Buffer until Relay works (12-31).
- [x] Game link line in YouTube descriptions (12-31).
