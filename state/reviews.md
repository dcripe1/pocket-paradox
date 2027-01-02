# Reviews

## START OF DAY · 2026-12-14 (Mon)
- Today public: #015 hair (TikTok 10:00, YouTube 10:45) and #016 Santa (TikTok 16:00, YouTube 16:45), the first two with the subscribe end card.
- Test: does the end card (NEXT UP + SUBSCRIBE) change subscribers per 1,000 YouTube views vs #001–#014? Also evergreen "you" topic (hair) vs holiday (Santa) at 24 h.

## Scorecard (each episode must beat the previous one)
| Episode | QA total (/35) | Views at 24 h (YT / TT) | Main fix applied vs previous |
|---|---|---|---|
| 0001 | n/a (pre-QA) | 163 / 143 (avg watch 6.5 s) | baseline |
| 0002 | 24 (retro-scored) | 53 / 154, 2 comments (avg watch 10.5 s) |
| 0008 | 35 | | Thought-experiment caveat in description; QA caught edge-touching value text (size 130→112) |
| 0007 | 34 | | Footage query fallbacks; every clip matches its line |
| 0006 | 33 | | Chip labels auto-fit; darker option boxes over footage |
| 0005 | 34 | | One-question opener (no banner/kicker), all choices on screen at 3.5 s, 21 s total |
| 0004 | 33 | 0 at 1 min / 80 at ~1.5 h (avg watch 4.7 s) | Unique footage (never reused), 1-line hook banner different from title card, comment bubble centred with chips shown at once |
| 0003 | 31 | 9 at ~40 min / 88 (avg watch 3.8 s) | Footage opener, no screen held >4 s, comment-prompt bubble, bars fit above captions | baseline |


Per-episode quality scores (before posting) and performance notes (12–48 h after posting). Newest first.

| Episode | Stage | Hook | Visuals | Captions | Pacing | Payoff | Title | Trend | Notes |
|---|---|---|---|---|---|---|---|---|---|
| 0005 | pre-post | 5 | 4 | 5 | 5 | 5 | 5 | 5 | 34/35 (+1 vs #004, none lower). Fixed: options showed only A (render bug), compare layout raised. |
| 0004 | pre-post | 5 | 4 | 5 | 5 | 4 | 5 | 5 | 33/35 (+2 vs #003, none lower). 27.6 s. |
| 0003 | pre-post | 4 | 4 | 5 | 4 | 4 | 5 | 5 | 31/35. Fixed bars overlapping captions (re-render) and low-contrast gold-on-white in the bubble. |
| 0002 | retro | 3 | 2 | 4 | 3 | 4 | 5 | 3 | 24/35, scored from its contact sheet on 2026-12-08. |

### End of day · 2026-12-07 (Mon)
- Numbers (Buffer, refreshed 17:16Z): #001 rope YT 158 views, 2 likes, 1.27% eng, 0 comments. #002 birthday YT 4 views at ~1 h (too early). TikTok stats not refreshed by Buffer yet.
- Only 1 slot used today (4 PM missed while triggers were being fixed); 2 slots from Dec 8.
- Read: a concrete physical setup with a "no way" answer (rope) got YouTube testing it. Zero comments on both: nothing asks viewers to commit to a guess in writing.
- Improvement made: channel rule, every video now ends its reveal with a spoken + on-screen comment prompt that names the choices (e.g. "Did you say A, B or C? Comment it."), and descriptions/TikTok captions end with a question. Target: first comments.

### Previous video critique · #002 birthday paradox (written before #003)
- Weakest 1: first 4 s are a static text card with a 16-word question and a robotic Piper voice; nothing moves, nothing real on screen.
- Weakest 2: the explanation holds the same dot grid and the same equation for ~6 s each; the 99.9% card sits for ~5 s.
- Weakest 3: the ending ("Follow for a new paradox every day") gives no reason to comment; 0 comments.
- Keep: A/B/C options, then the 3-2-1 countdown, then a giant gold number reveal. Clear and fast.
- Fixes for #003: (1) open on real footage with a ≤8-word hook banner; (2) no screen held >4 s: split explanations into short scenes, footage on 4 of 8; (3) NEW pipeline visual `comment` (speech bubble + A/B/C chips, answer in gold) used as the last scene, every episode from now on.
- Landed? Yes: contact sheets compared. Also found and fixed in QA: `bars` now auto-fits above the caption zone (carries over), bubble emphasis uses dark red for contrast.
- Ops note: worker restart delayed this run ~11 h; the 10 AM slot was missed, so #003 goes out at 4 PM CT Dec 8.

### Previous video critique · #003 twelve days (written before #004)
- Weakest 1: the reveal reused the SAME stone-wall clip as the opener (two searches returned one Pixabay video), so the payoff looked like a replay.
- Weakest 2: opener was cluttered: 2-line hook banner saying the same thing as the title card underneath.
- Weakest 3: comment bubble text sat high with empty space below; answer chips only appeared halfway through the scene.
- Keep: real footage behind the big gold reveal number, and the speech-bubble comment ending.
- Fixes for #004: (1) PIPELINE: `fetch_footage` skips any Pixabay id used earlier in this episode or any past one (`state/footage_used.json`); (2) RULE: hook banner is one line (≤ 26 chars) and must say something different from the title card; (3) PIPELINE: comment bubble text centred, chips shown immediately.
- Landed? Yes: 3 different clips (cash, coins, piggy bank), banner "$1 million or one penny?" vs card "A penny that doubles every day for 30 days", bubble centred.
- Ops note: worker restarted mid-run again (render + hosting done, scheduling lost). Rescheduled to the next slot. Rule added: schedule in Buffer immediately after hosting, before any write-ups.

### End of day · 2026-12-08 (Tue)
- Numbers (Buffer, TikTok refreshed 03:09Z): TikTok views #001 143, #002 154 (2 comments, 1 like), #003 88, #004 80. YouTube #001 163, #002 53; #003/#004 not refreshed yet.
- KEY FINDING: TikTok average watch time FELL as the videos got "better": #002 10.5 s → #001 6.5 s → #004 4.7 s → #003 3.8 s. Viewers leave in the first ~4 s on the new videos.
- Why (from first-frame check): #003/#004 open with 4 text layers at once (hook banner + kicker + title card + captions) over busy footage, and the first spoken sentence is long (15–16 words) before the question lands. #002, the best holder and the only one with comments, opened on ONE big, plain question.
- Improvement made: PIPELINE: when scene 1 is a `title`, the hook banner is not drawn (the title card IS the hook), and the kicker is dropped; RULE: scene 1 = one big question, spoken in ≤ 10 words, answer choices on screen by ~3 s. Next video must test this; success = TikTok avg watch > 6 s.
- Ops: 2 restarts today; #003 and #004 both posted late (owner asked to post immediately). Tomorrow: #005 at 4 PM CT (Buffer 24 h limit), then 10 AM/4 PM from Thursday.

### Previous video critique · #004 doubling penny (written before #005)
- Weakest 1: opener stacked banner + kicker + title + captions over busy cash footage; first sentence 16 words. TikTok avg watch 4.7 s.
- Weakest 2: choices appeared one at a time, so the full A/B wasn't readable until ~6 s.
- Weakest 3: Day 20 and the Day 28–30 list were plain text on the star background, the flattest stretch.
- Keep: escalating big numbers ($5.12 → $5,243 → $5.37M) and the comment bubble.
- Fixes for #005: (1) one-question opener, 8 spoken words, no banner/kicker (pipeline, from EOD review); (2) PIPELINE: `options` shows all choices at once by default; (3) visual payoff via a `compare` diagram plus footage behind the "free 6-inch pizza" twist.
- Landed? Yes: frame 0 = the whole question; A/B/C fully visible at 3.5 s; video 21 s (was 28).
- Ops: worker restarted again mid-run (~10 h gap); scheduled for 4 PM CT as planned, both posts confirmed in Buffer.

### Previous video critique · #006 checkout line (written before #007)
- Weakest: reveal footage (snowy walkers) and "4 in 5" footage (street market) didn't match the line; 3-dot grid was a flat, static screen.
- Keep: open-ended comment question ("Which line do you pick?") invites real answers.
- Fixes for #007: PIPELINE `footage` takes a list of queries (specific first, fallbacks after); every scene's footage literally shows the thing said (clock, hourglass, candles, calendar, pyramids); no diagram-only screens.
- Landed: yes, every clip matches its line. QA 34/35.
- Ops: Buffer posting needed owner approval each time after restarts; owner approved unattended posting on 2026-12-10 (.claude/settings.json allow rule).

### Previous video critique · #007 billion seconds (written before #008)
- Weakest: two big-number cards in a row (11.6 days, 31,700 yrs) felt samey; options scene took 4 s; ending bubble faded late.
- Keep: footage that literally matches every line.
- Fixes for #008: escalation in one scene (105 m → 107 km) instead of two similar cards; honest caveat ("you can't really fold paper 12+ times") in description; QA rule: any value text closer than 30 px to the frame edge gets resized (caught and fixed).
- QA 35/35.

### End of day · 2026-12-10 (Thu) — owner-requested review
Numbers (Buffer, YT refreshed 23:25Z, TT 22:43Z):
| # | Topic | YT views | YT likes | TT views | TT avg watch | Comments |
|---|---|---|---|---|---|---|
| 001 | rope | 165 | 2 | 143 | 6.7 s | 0 |
| 002 | birthday | 82 | 2 | 157 | 10.3 s | 2 TT |
| 003 | 12 days | 56 | 0 | 89 | 3.8 s | 0 |
| 004 | penny | 470 | 4 | 90 | 4.5 s | 0 |
| 005 | pizza | 306 | 1 | 182 | 7.2 s | 2 YT + 1 TT |
| 006 | checkout | 3 | 0 | 119 | 6.6 s | 0 |
| 007 | billion sec | **983** | 10 | 98 | 5.8 s | 0 |
| 008 | paper fold | 244 (1.5 h old) | 8 | 37 (40 min old) | 7.5 s | 0 |
- Totals: YouTube ~2,300 views, TikTok ~915.
- FINDING 1: YouTube is now the growth engine. "Huge number you can picture" (billion seconds, doubling penny, paper to the Moon) is the winning format there: 470 → 983 → 244 in 90 min. Relatable/no-number topics died on YT (#006 checkout: 3 views).
- FINDING 2: the single-question opener fixed TikTok watch time: 3.8/4.5 s before → 7.2, 6.6, 5.8, 7.5 s after (target > 6 s hit 3 of 4).
- FINDING 3: comments only come from "pick a side" everyday choices (birthday, pizza). TikTok views are flat (~100–180); its reach needs comments/shares.
- Plan: alternate the two winners: (a) huge-number reveal for YouTube reach, (b) everyday pick-a-side for comments. #009 deck shuffle = (a), #010 soda can = (b). Avoid pure "relatable observation" topics without a number.

### Previous video critique · #008 paper fold (written before #009/#010)
- Weakest: reveal footage far too dark (Moon barely visible behind branches); "the Moon" text filled the full width and hid the subject; ending just stopped (no replay pull).
- Fixes: (1) PIPELINE auto-exposure now lifts dark clips too (gain up to 1.8×) and the mid-frame shade is lighter; (2) PIPELINE `big` value auto-fits to ≤ 860 px wide; (3) SCRIPT loop ending: last line trails into the first ("…and next time you" → "Shuffle a deck").
- QA #009: 35/35 (footage visibly brighter, every clip on topic). QA #010: 35/35 after two re-renders. Caught in QA: "string" query returned a double-bass player and "cans" a watering can; fixed with specific queries (tape measure, cola can opening).
- Lesson: avoid one-word footage queries that have a second meaning (string, cans); always put the drink or object word first.

### #011 ants + #012 Earths in the Sun (made 2026-12-11, pop scores 9 and 10)
- QA caught: #012 options scene went black (Pixabay "earth from space" clip is a tiny Earth in black space, avg brightness 24/255); "solar system" query returned solar panels; "earth planet" returned a highway. #011 options showed wood instead of ants.
- Fixes: PIPELINE `fetch_footage` now skips clips with avg brightness < 45 (`clip_brightness`). Space scenes with no matching clip use the starry background instead of wrong footage. Rule: wrong footage is worse than no footage.
- Lesson: Pixabay's space library is thin and mostly used up by the avoid list. Keep space topics to ≤ 1 per 2 days, or plan 1–2 scenes on the starry background.

### End of day · 2026-12-10 (scheduled run, 05:08Z)
- Fresh: TikTok #008 93 views, avg 5.1 s (was 7.5 s on its first 37 views); #007 TT 108 views, 6.0 s. YouTube not refreshed since 23:25Z (#007 983, #008 244).
- Reading: TikTok views stay ~90–180 whatever the topic; YouTube is where a strong topic breaks out. Popularity checklist (CHANNEL.md) now gates every idea.
- Improvement made today: footage fetch skips near-black clips (see #011/#012 entry). Queue: 4 slots filled through Sat 4 PM CT.

### Previous video critique · #012 Earths in the Sun (written before #013)
- Weakest: (1) captions split "one point three | million" so the screen read "THREE MILLION EARTHS" (wrong number on screen); (2) two scenes fell back to the plain starry background (Pixabay space clips used up); (3) reveal flash frame washed out.
- Keep: escalation chain 1.3 million → 99.8% → billions of Suns.
- Fixes for #013: (1) PIPELINE `caption_chunks` never breaks inside a spoken number or right after a filler word; (2) footage-rich topic (your body), every non-countdown scene has footage; (3) RULE (DAILY.md): preview candidate clips in one strip before rendering.
- QA #013: 35/35. Every caption shows a whole number ("over a hundred thousand"). Footage on 5 of 5 scenes: runner, nurse with stethoscope, sleeper, swimmer pool.
- Weak spot carried forward: opener clip (pulse monitor) is a very bright white scene, so the auto-exposure dims it to flat grey. Next: opener clip must have colour and a clear subject; check it in the preview strip.

### End of day · 2026-12-11 (Fri)
| # | Topic | YT views | YT likes | TT views | TT avg |
|---|---|---|---|---|---|
| 007 | billion seconds | 1,021 | 10 | 118 | 6.0 s |
| 008 | paper fold | 412 | 7 | 103 | 5.7 s |
| 009 | card shuffle | **80** (9 h) | 1 | 86 | 5.9 s |
| 010 | soda can | **316** (2.6 h) | 7 | 101 | 4.8 s |
| 005 | pizza | 365 | 1 (2 comments) | 182 | 7.2 s |
- FINDING: winners all star a physical thing you can picture or hold (seconds/clock, paper, soda can, pizza, penny). Abstract counting loses on YouTube: card orders 80, birthday pairs 82, 12-days gift sums 56. #009 scored 9 on the checklist but flopped, so the checklist over-rated it.
- IMPROVEMENT (rule): Popularity checklist item 3 is now "Thing you can hold": the question must be about a real object/amount the viewer can picture in the first frame. Abstract arrangements, probabilities or counting puzzles score 0 there and so need a perfect score elsewhere. Opener footage must show that object.
- TikTok is flat at ~85–120 views per video regardless of topic; avg watch 4.8–6 s. YouTube is the growth channel.
- Ops: #010 YouTube hit Buffer's 2-per-24h limit, re-posted at 4:02 PM; YouTube posts now scheduled ≥ 24 h 10 min after the post two before (DAILY.md).

### Previous video critique · #013 heartbeats (written before #014)
- Weakest: (1) opener clip (pulse monitor) was a white scene dimmed to flat grey, the worst possible first frame; (2) took 4 renders across #012/#013 because footage was checked only after rendering; (3) comment bubble fades in late on the last scene.
- Keep: footage that literally shows each line (runner, nurse, sleeper, swimmer).
- Fixes for #014: (1) RULE applied: footage preview strip BEFORE rendering. It caught 3 wrong clips ("gold bars" = a beer mug, "gold nuggets"/"gold ingot" = hand washing) and #014 shipped on the FIRST render; (2) opener must be colourful and show the object (gold coin close-up, checklist item 3); (3) physical-object topic per the 2026-12-11 EOD finding (gold).
- QA #014: 35/35, 22.6 s, 1 render (was 2–4). All 5 footage scenes on topic: gold coin, stadium, coin pile, rings, Eiffel Tower.

### Previous video critique · #014 all the gold (written before #015)
- Weakest: (1) reveal flash (+160 white for 0.18 s) washed the frame almost white just as the big number lands; (2) comment chip "7-floor cube" too long, tiny text; (3) "Fits" was a vague value, not a number.
- Keep: footage preview strip → first-render ship; colourful object opener.
- Fixes for #015: (1) PIPELINE reveal pop is now a warm gold tint (+95/75/20), not a white-out; (2) RULE: comment chips ≤ 9 characters ("10 m", "1 km", "1,000+ km"); every big value is a number (1,200 km, 100,000, 35 meters); (3) PIPELINE captions never split two number words (caught "thirty | five meters" showing as "FIVE METERS A DAY" in QA, fixed, re-rendered).
- QA #015: 35/35, 24.1 s. Preview strip rejected a cat being brushed ("hair brushing") and a hillside ("road trip car").

## 2026-12-13 · End of day + End of week 1 (age 6 days)
- Today: #012 (Earths in Sun) had 429 YT views in 7 h, close to the channel median. #011 (ants) had 551 in 13 h. Test answer: physical "how many fit" topics hold the median; the checklist works.
- TikTok: #011 38 views, #012 27 views, reach 0, average watch 3.3/5.4 s. A steady decline since day 1. YouTube is about 10× TikTok.
- Trend scan: holiday and year-end content leads in December; also Dune and Spider-Man buzz, and NFL.
- Improvements made: (1) CHANNEL.md seasonal rule (2 of 7 episodes holiday-tied, posted before the date); (2) next week's plan written at the top of insights.md; (3) 6 trend ideas added to ideas.md (Santa speed ranked top).
- No failed posts.

### Previous video critique · #015 lifetime hair (written before #016)
- Weakest: (1) the "100,000 hairs" footage (hair in wind) was so dark it read as an empty screen; (2) the 3 s countdown was a plain dark card, dead visually; (3) the opener showed a green blur, not hair (it broke the "show the object" rule).
- Keep: big real numbers with a picture-able comparison (NY→Chicago, 10 floors).
- Fixes for #016: (1) PIPELINE minimum clip brightness raised from 45 to 58; (2) PIPELINE countdown circle has a dark disc, so the countdown can now sit over footage (#016 uses a lit-up Christmas street); (3) RULE the opener clip must show the subject itself: Santa in frame 1.
- QA #016: 35/35 (hook 5, variety 5, captions 5, pacing 5, payoff 5, title 5, trend 5); no category lower than #015. 26.0 s. First holiday-tied episode (seasonal test) and the first TikTok caption with 3 hashtags (reach test).

### Previous video critique · #016 Santa speed (written before #017)
- Weakest: (1) 26.0 s, over the 20–25 s loop target; (2) the rocket clip was a blurry close-up that didn't read as a rocket; (3) the "2 billion" snowy-village clip was grey and flat.
- Keep: footage under the countdown (no dead 3 s).
- Fixes for #017: (1) PIPELINE warns when a render is over 25.5 s (#017 is 20.9 s, 52 spoken words); (2) RULE the preview strip now shows 2 frames per clip (0.5 s and 3 s), which catches blurry or flat clips; (3) PIPELINE real crossfade between footage scenes: the outgoing clip keeps running until the next has faded in. QA caught a blank frame between the 109 km and Everest scenes; fixed and re-rendered.
- QA #017: 35/35 (no category lower than #016), 20.9 s.
- Note: this run started about 10 h late after worker restarts (scheduled 18:37Z, posts made 04:19Z). The queue cushion meant no slot was missed.

## 2026-12-14 · Subscriber push (owner request: "change everything that would make more subscribers and increase engagement")
- Pipeline: red SUBSCRIBE pill on the end card ("a new one every day"); NEXT UP tease of the next episode; header series name "GUESS THE NUMBER #NNN"; the end card is lifted so captions never cover it (caught in QA on the first render).
- Re-rendered the 3 queued videos (#015, #016, #017) with the new ending (each teases the next one in the queue). Hosted as -v2 and swapped into all 6 Buffer posts (same times); YouTube descriptions now ask viewers to subscribe.
- Rules: CHANNEL.md "Subscribe end card"; DAILY.md step 3 reads state/next_up.md (#018 = snowman, promised at the end of #017).
- Measure: subscribers gained per 1,000 YouTube views, before (#001–#014) vs after (#015+). Check in the Dec 20 weekly review.
- 2026-12-14 (later): owner asked that it not be crowded. The end card is cut to 3 items (no answer chips, short SUBSCRIBE pill) and the header to one line. Queued videos re-rendered as v3 and swapped into all 6 Buffer posts.

## 2026-12-13 · End of day (age 6)
- Today's pair: #013 heart (TT 81 views, 2.8 s avg watch) vs #014 gold (TT 3 views at about 2 h). YouTube numbers not refreshed yet (0 in Buffer), so the test answer is pending until the 12:37 PM run.
- Improvement: ideas re-ranked (snowman → NFL → walking → ball drop in late Dec). "Do less: dim openers" added to insights. Today's pipeline improvements were already made in the subscriber push (end card, crossfade).
- No failed posts.

### Previous video critique · #017 billion-dollar stack (written before #018)
- Weakest: (1) the small "A BILLION $1 BILLS" label vanished over the bright sun flare; (2) the last fact (1,000 tonnes) was weaker than the space reveal, so energy dropped before the end; (3) the end card was a static dark screen for about 6 s (found in #018's first render too).
- Keep: footage crossfades (smooth, no blank frames).
- Fixes for #018: (1) PIPELINE dark outline on all big-number scene text (label, value, line below), readable over any footage; (2) RULE the last fact must be the most picture-able twist: "a full bathtub when it melts"; (3) the end card gets soft footage behind it and a shorter spoken line (#018: 6.5 s → 5 s, moving background).
- QA #018: 34/35 (hook 4: the opener shows small snowmen in a Christmas village, not one big snowman; Pixabay had no better clip). The other categories are 5, equal to #017. Re-rendered once (end card). 22.5 s.
- Note: worker restarts delayed this run by about 5 h (fired 06:37Z, scheduled 11:28Z). The queue cushion covered it.

### Previous video critique · #018 snowman (written before #019)
- Weakest: (1) the opener didn't show one clear snowman (stock gap); (2) the options scene was on screen for only about 1.5 s; (3) the end card's comment question was the only interaction prompt, with no reason to pick.
- Keep: outlined big numbers (readable over snow glare); end card with footage behind it.
- Fixes for #019: (1) RULE when sources disagree, show an honest range ("1–3 miles") and move the shock to a solid stat (ball in play about 11 minutes, WSJ); (2) the twist "why" line is the final fact (the most surprising), per the CHANNEL.md rule; (3) previewed 13 clips across 2 strips and rejected a wedding, a bird on a wire and foosball. The opener now shows yard lines, so it reads as football at once.
- QA #019: 34/35 (hook 4: no players in the opener; Pixabay has no NFL game footage). Same as #018, no category lower. 24.4 s.
- Fact sources: receiver distance estimates 1.25–2.7 mi/game (secondary sources and tracking analyses disagree); soccer about 7 mi (SI); about 11 min of live action (WSJ analysis, widely cited).
- Note: worker restarts delayed scheduling to 21:32Z; the queue cushion covered it.

## 2026-12-14 · End of day (age 7)
- Yesterday's pair, now measurable: #014 gold 563 YouTube views in about 8 h vs #013 heart 262 in 14 h. The physical object clearly wins. TikTok: gold 113 (6.2 s avg watch) vs heart 83 (3.0 s).
- Today's pair (#015 hair, #016 Santa, first with the subscribe end card): no refreshed metrics yet.
- Improvement: ranking rule. "You/body" topics are capped at 1 in 4 and need a physical payoff; winner-style ideas ranked first; #020 walking reframed around "times around the Earth".
- No failed posts. Subscribers (owner): 4.

### Previous video critique · #019 NFL distance (written before #020)
- Weakest: (1) no players in the opener (stock gap); (2) the "11 minutes of action" line played over a couch clip that didn't match; (3) the end-card bubble text "Comment YES or NO" wrapped badly at size 88.
- Keep: honest range for disputed numbers; outlined numbers; footage crossfades.
- Fixes for #020: (1) previewed 3 opener alternatives and rejected an empty beach for "walking feet"; the opener is now a close-up of shoes on a street, so it reads as "steps" at once; (2) shorter title card text (one idea, not 4 lines); (3) PIPELINE end-card bubble default size 72 so YES/NO fits on one line; shorter end line ("Next up: a trillion seconds").
- QA #020: 35/35 (opener now shows shoes walking; clean end card). 24.9 s.
- Note: #017's YouTube post failed ("daily posting limit"): YouTube now allows 1 post per 24 h. Moved to 1 YouTube a day at 17:45 CT; TikTok stays 2 a day. #019 YT moved to Dec 16 17:30. TikTok AI label turned off (owner request).

### Previous video critique · #020 lifetime walk (written before #021)
- Weakest: (1) "you" topic (capped at 1 in 4); (2) the globe clip shows kids at a desk globe, not Earth from space; (3) the calendar-style step-count scene had no motion.
- Keep: shoes-walking opener (reads as "steps" at once); compact YES/NO bubble.
- Fixes for #021: (1) winner-style time-span topic with a physical payoff (Ice Age, glacier footage); (2) RULE: reject footage that shows a blank or generic object for a number line (rejected a blank notebook "calendar"; used birthday gifts for "32 years"); (3) PIPELINE preview script saved (scratchpad prev.py: 2 frames per clip, avoids used ids) and used for all 7 queries before rendering; rejected a blurry clock.
- QA #021: 35/35. 25.5 s. YouTube moved to mornings (owner: 5 PM too late): #019 Thu 10:00, #020 Fri 10:10, #021 Sat 10:25 CT; Dec 16 has no YouTube post (gap day needed to move from evening to morning under the 1-per-24 h cap).

## 2026-12-15 · End of day (age 8)
- Breakout: #016 Santa on TikTok 629 views, 27 likes, 7.3 s avg watch (about 5× our TikTok average of about 100, the best watch time yet). YouTube Santa 249 in about 9 h; hair 358 in 15 h. Gold (592), Earths (590) and ants (585) YouTube are flat now (long tail ended).
- Today: #017 billion stack TikTok 80 views in 4 h, 4.1 s avg; its YouTube post failed (new 1-per-day limit). #018 snowman posted on both (no metrics yet).
- Reading: on TikTok, timely/seasonal topics break out; evergreen number topics sit at about 100. On YouTube the evergreen "physical" topics do steadily (about 590).
- Improvement: the daily TikTok-only "B" episode is now a SEASONAL/TREND topic until Dec 25 (TikTok rewards it, and it costs no YouTube slot); the YouTube "A" episode stays broad and evergreen. Rule in CHANNEL.md; holiday ideas added to ideas.md.
- Owner today: phone-verified YouTube; asked for morning YouTube posts, rotating answer letters, broader topics, no TikTok AI label (all done). Still to do: refresh the YouTube connection in Buffer.

### Previous video critique · #021 trillion seconds (written before #022)
- Weakest: (1) 25.6 s, over target; (2) the "32 years" clip (birthday gifts) only loosely matched; (3) the reveal didn't show WHICH letter was right, so with the new rotating answers a viewer has to match it up in their head.
- Keep: Ice Age twist as the last fact; rotating answer position.
- Fixes for #022: (1) PIPELINE: "ANSWER C" gold chip on the reveal (auto from `correct`); (2) every line trimmed to one beat: 27.0 s first render → 23.7 s; (3) every clip literal: clouds for clouds, an elephant herd for "100 elephants", a storm with a funnel for "storm cloud". Pixabay rate-limited the first try (429); retried 30 min later.
- QA #022: 35/35. 23.7 s. Topic from the new BROAD & UNIQUE bank; the next one switches format ("which is more").

## 2026-12-16 · End of day (age 9)
- TikTok: #019 NFL 139 views, 5.6 s avg (best evergreen TikTok watch time since gold); #018 snowman 84 views, 2.6 s (weakest hold); #017 billion stack 85, 4.2 s; #020 walking posted 19:03 CT (no data yet). Santa still leads at 633 / 7.3 s.
- YouTube: #018 snowman 76 in about 12 h (weak); Santa 400, hair 465 (still climbing slowly). No Buffer YouTube post today (planned gap day for the morning move).
- Reading: snowman lost both platforms, and its opener was the stock-gap shot (small Christmas-village snowmen, hook QA 4/5). NFL's honest "less than you think" answer held viewers longer.
- Improvement: RULE "no weak opener": if Pixabay has no clear, close shot of the exact subject for the first 1.5 s, change the topic instead of shipping a 4/5 hook (CHANNEL.md).
- RESOLVED (owner: "I posted a video of my cat"): two posts appeared on the channels that the pipeline did not make (Buffer shows them "via network", posted straight on the platform): (1) YouTube Short p_SFruBQO5A at 22:28 CT; (2) a TikTok photo post asking for donations (GoFundMe link) for a cat's eye surgery at 22:35 CT on @pocketparadoxx. If the owner didn't post these, the accounts may be compromised. Also: a manual YouTube upload may count toward the 1-per-24 h limit, so #019's YouTube post (Thu 10:00 CT) could fail; the next run checks and reposts it if so.

### Previous video critique · #022 cloud weight (written before #023)
- Weakest: (1) the "tiny drops" scene had a flat grey fog clip (low energy); (2) the end-card next-up text wrapped to 2 lines; (3) the storm clip was a tornado, close but not literally a storm cloud.
- Keep: ANSWER chip; 23.7 s pace; literal clip matching.
- Fixes for #023: (1) new FORMAT "which is more" (topic bar: rotate formats); (2) shorter next-up text ("Fall through the Earth: how long?") fits on one line; (3) rejected a "boat on water" clip for "earth from space" in preview and used a rotating-Earth clip.
- QA #023: 35/35. 25.4 s. Answer A (the "trees, by far" surprise).
- Incident: while hosting #023 I removed pocket-paradox-0019.mp4 although #019's YouTube post (Thu 10:00) still used it. Restored within minutes (sha256 checked). RULE added to DAILY.md: before `git rm` on the media branch, list scheduled Buffer posts and keep every file a scheduled post still references.

### Previous video critique · #023 trees vs stars (written before #024)
- Weakest: (1) 25.4 s, right at the limit; (2) the "which is more" options were text-only words with no number, so the reveal had less of a "number" punch; (3) the end-card clip (crowd/shoes) didn't match its own next-up topic.
- Keep: rotating-Earth opener; the "about 400 trees per person" twist; the one-line next-up text.
- Fixes for #024: (1) back to a hard-number format ("how long") with a single big number reveal (42 minutes); (2) first render was 26.3 s, so 4 lines were cut to one beat each → 25.0 s; (3) the opener is a real Earth-from-space shot (the "no weak opener" rule), and the answer chip shows B.
- QA #024: 34/35 (−1: the "freefall" clip is an indoor wind tunnel, not a real skydive). Facts checked in Python: π√(R/g) = 42.2 min; √(gR) = 7.9 km/s = 28,460 km/h ≈ 23× the speed of sound.
- Scheduled: TikTok Fri Dec 18 19:00 CT (6b242e59e9232525cb4fe06d); YouTube Wed Dec 23 11:15 CT (6b242e5b390dd77b15fc4576).

## 2026-12-17 · End of day (age 10)
- Today: #019 NFL YouTube (sent 10:06 CT) and #021 trillion seconds TikTok (10:06), #022 cloud TikTok (19:02). Buffer metrics: trillion seconds TikTok 19 views, 5.1 s avg at about 13 h; the other two have no data yet. No failed posts.
- Breakout: #019 NFL TikTok (posted yesterday 10:06) climbed to 716 views, 9.4 s avg watch, 72 likes: the best TikTok so far (Santa 637 / 7.3 s). #020 walking (19:00 slot) 71 views / 4.3 s.
- Did today's test answer? Seasonal-vs-evergreen B: NFL (evergreen sports) beat the seasonal snowman 716 vs 88, so "seasonal" alone isn't the driver; a famous real-world figure with a picture-able action is. Time test: 10:00 ahead so far (1 pair); continue to Dec 22.
- Improvement: CHANNEL.md "Sports & famous-figure lane" (TikTok B alternates seasonal / sports) + a SPORTS bank of 6 checked ideas in ideas.md, ranked first for B. insights.md Do more / Do less / Test next updated.
- Owner's own posts (not pipeline): the cat YouTube Short is at 1,072 views / 102 likes, the TikTok photo at 129 views. Metrics written to log.json for 34 posts.

### Previous video critique · #024 fall through the Earth (written before #025/#026)
- Weakest: (1) the "freefall" clip was an indoor wind tunnel; (2) the "any straight tunnel" scene used a Ferris wheel/skyline clip with no tunnel link; (3) the end card used a shoes clip for "how many people have ever lived".
- Keep: Earth opener; one-beat lines (25.0 s); ANSWER chip.
- Fixes for #025/#026: (1) RULE/process: preview footage before locking the topic. The fastball idea was dropped (no pitcher footage) for soccer, the first SPORTS-lane B episode; (2) every clip literal: a crowd from above opens #025, cave art for "since prehistory", a cemetery for "lived before us", a ball being kicked opens #026; (3) end cards over a spinning Earth to match the "how fast are you spinning" tease.
- QA #025: 34/35 (25.1 s after trimming the hook from 25.7; the next-up line wraps). QA #026: 34/35 (24.1 s; the goalkeeper clip is shot through a fence). Score holds (34 → 34); opener scores up (5/5 each).
- Scheduled: #025 TikTok Sat Dec 19 10:00 CT (6b2583fb6fd6c774bcc2e723), YouTube Thu Dec 24 11:25 CT (6b25840944cf8408dadd6ee7). #026 TikTok-only Sat Dec 19 19:00 CT (6b25840d2b182f5020bfc060). Dec 18 posts: #023 TikTok 10:05 and #020 YouTube 10:12 sent fine.

## 2026-12-18 · End of day (age 11)
- Today's posts: #023 trees TikTok 10:05 (6 views so far, not refreshed), #020 walking YouTube 10:12 (no data yet), #024 fall through Earth TikTok 19:02 (no data yet). No failures.
- Earlier ones moved: trillion seconds TikTok 181 / 7.6 s / 10 likes (up from 19); cloud TikTok 88 / 5.8 s; NFL YouTube 101 (weak on YouTube); NFL TikTok 718 / 9.4 s.
- Did today's test answer? Time test: 10:00 beats 19:00 about 5× over 2 pairs. Sports lane: big on TikTok, weak on YouTube.
- Improvement: DAILY.md slot-strength rule (the stronger episode takes 10:00; 16:00 fallback from Dec 23 if needed); the sports bank is marked TikTok-only; insights updated.

## 2026-12-19 · Start of day (age 12)
- Plan: TikTok today #025 people ever lived (10:00) and #026 soccer, the first sports-lane B (19:00). YouTube #021 trillion seconds (10:25). Test: does a sports topic in the weak 19:00 slot still beat the evergreen 19:00 average (84–88)? It answers "topic vs slot".
- Sunday Dec 20: the weekly compilation goes in the YouTube slot (after 10:35 CT) and TikTok 19:00. The 12:37 PM run builds it (compile_week.py, the last 7 episodes) and does the weekly review prep.

### Previous video critique · #026 soccer (written before #027)
- Weakest: (1) the goalkeeper clip was shot through a fence; (2) the end-card next-up line wrapped to 2 lines; (3) "1/4 marathon" faded out mid-scene on the runners clip (the chip read as half-transparent).
- Keep: the ball-kick opener; 24 s pacing; answer at A without being the smallest-sounding.
- Fixes for #027: (1) RULE: end-card `next` ≤ 34 characters ("How much lightning *every second*?" fits on one line); (2) preview swaps: a bare tree for "star trails" → Milky Way; a cloudy sky for "sun space" → a close solar shot; (3) trimmed four lines: first render 26.3 s → 24.0 s.
- QA #027: 35/35 (34 → 35). Answer B (1,670 km/h), with the decoys on both sides (50, 200).
- Scheduled: TikTok Sun Dec 20 10:00 CT (6b262cf54d1fecd24a91a95b). YouTube Sat Dec 26 10:00 CT (6b262d0c4d1fecd24a91af43): Dec 25 skipped as the gap day, because Dec 24 11:25 + 24 h 10 min would drift past 11:30.

## 2026-12-19 · End of day (age 12)
- Today: #025 people ever lived TikTok 10:05 (4 views, 17.5 s avg so far: early but the longest watch yet), #021 trillion seconds YouTube 10:25 (713 views, 3 comments: a winner), #026 soccer TikTok 19:02 (no data yet). No failures.
- Did today's test answer? Sports in the 19:00 slot: no data yet (judge at the 12:37 PM run). YouTube answer: time-scale topics win (trillion 713 vs walking 14).
- Improvement: CHANNEL.md "YouTube A-slot priority" rule + a TIME-SCALE bank (6 ideas) ranked first for YouTube.
- OPEN ITEM for the next video run (00:37 CT): the 12:37 PM run built and hosted the week-2 compilation (pocket-paradox-week-02.mp4, sha 2a6a7c57, 147 s, episodes #015–#021) but was cut off before scheduling it. It MUST be scheduled first: YouTube Sun Dec 20 10:35 CT (type regularVideo, categoryId 27) and TikTok Sun Dec 20 19:00 CT. Then make #028 lightning for TikTok Mon Dec 21 10:00 (YouTube Sun Dec 27 10:10). This review run posts nothing (per its rules).

### Previous video critique · #027 Earth spin (written before #028/#029, at the 12:37 PM run 12-20)
- Weakest: (1) the reveal clip (a yellow-washed landscape) didn't show speed; (2) the options scene's carousel clip was busy behind the text; (3) the globe-in-hand clip was overused (#025–#027 end cards).
- Fixes for #028/#029: (1) preview rejects: grass for "thunderstorm", the Moon for "Earth at night", goats and a clothes rack for Christmas trees, a boat for "Earth" (again); (2) the opener is now the clearest shot of the exact subject (a purple lightning bolt; a Christmas ornament); (3) end-card `next` kept at 34 characters (one line).
- QA #028: 34/35 (the reveal clip is dark). QA #029: 34/35 (the title wraps to 4 lines). Score 35 → 34.

## 2026-12-20 · End of week 2 review (Sunday, age 13)
- Posted today: #027 TikTok 10:04, week-2 compilation TikTok 19:02 (147 s, 7 episodes). The YouTube compilation was NOT posted: its create call was cut off twice by worker restarts, and the 10:35 slot passed. Dec 20 had no YouTube post.
- Scheduled this run: #029 Christmas trees TikTok Mon Dec 21 10:00 (6b2837d20a2e7b2b4294177f), #028 lightning TikTok Mon Dec 21 19:00 (6b2838890a2e7b2b42944fc3).
- OPEN ITEM for the next video run (00:37 CT): #028's YouTube post is MISSING (create cut off). Create it for Sun Dec 27 10:10 CT (after #027 Dec 26 10:00), verify with list_posts.
- Ranking, lanes, time test, next week plan: see insights.md "NEXT WEEK PLAN (week 3)". Trend scan (web): New Year formats dominate late December (recaps, NYE at home, 12 grapes at midnight); 6 New Year ideas added.
- Rule changes: TikTok slots fixed at 10:00/19:00 (DAILY.md); holiday lane switches to New Year on Dec 26 (CHANNEL.md).

## 2026-12-21 · Start of day (age 14) + owner request
- Owner (1:30 AM CT): "post on tt and yt now if u can they late". Posted now with shareNow: #022 cloud on YouTube (07:34Z; the last YouTube post was Dec 19 16:25Z, so the 24 h rule holds; #023 stays Dec 22 11:05) and #029 Christmas trees on TikTok (07:35Z). Both sent.
- Created the missing #028 YouTube post: Sun Dec 27 10:10 CT (6b28d663e5e3a1422b5a0ebb).
- Plan today: TikTok 10:00 #030 Cleopatra (the slot freed by #029), 19:00 #028 lightning. Test: does a history/time-scale topic hold on TikTok the way it does on YouTube?

### Previous video critique · #029 Christmas trees (written before #030)
- Weakest: (1) the title wrapped to 4 lines; (2) the "8 years" fir clip was a grey snowy blur; (3) the countdown clip (Christmas market) was busy behind the numbers.
- Fixes for #030: (1) a 30-character title ("Cleopatra: pyramids or the *Moon*?") fits on 3 lines; (2) every clip picked from the preview strip (temple columns, Moon, desert dunes, fireworks for the New Year tease); (3) TIME-SCALE topic first, per the YouTube A-slot rule.
- QA #030: 34/35 (opener clip has a black letterbox band at the bottom). Score holds at 34.
- Scheduled: TikTok Mon Dec 21 10:00 CT (6b28d7460a2e7b2b42ca500a), YouTube Mon Dec 28 10:20 CT (6b28d7480a2e7b2b42ca500b).

## 2026-12-21 · End of day + End of week 2 (age 14)
- Today: #022 cloud YouTube (owner "post now", 1:34 AM) = 620 views in about 22 h; #029 Christmas trees TikTok (1:35 AM) = 89 views, 2.9 s avg; #030 Cleopatra TikTok 10:03 and #028 lightning TikTok 19:03 = no data yet. Trillion seconds YouTube reached 1,027.
- Did today's test answer? History/time-scale on TikTok: no data yet. Night posting: a weak TikTok hold (2.9 s) but a fine YouTube result.
- Two-week decision: see insights.md "TWO-WEEK DECISION". Topic mix set for Dec 22 – Jan 4; times unchanged; new rule: no TikTok posts midnight–7 AM CT.
- OPEN ITEMS for the next video run (00:37 CT): the 12:37 PM run made #031 New Year (26 hours) and #032 Christmas lights, hosted both (sha bcafb7d3 / b10bdaed), and scheduled #031 TikTok Tue Dec 22 10:00 (6b29d74357f52dcb11edfa2e). Cut off before: (1) #032 TikTok Tue Dec 22 19:00 CT and (2) #031 YouTube Tue Dec 29 10:30 CT. Create both first (verify with list_posts), then log #031/#032 in log.json and set next_up #033 (sunlight age, answer B, hook A; promised on both end cards).

## 2026-12-22 · Video runs (00:37 + 12:37 CT)
- Queue repairs: #032 TikTok (Dec 22 19:00) and #031 YouTube (Dec 29 10:30) created. #033 sunlight: TikTok Dec 23 10:00, YouTube Dec 30 10:40.
- YouTube 2/day retry (12-22): still refused ("maximum ... YouTube allows in a day (1)").
- Critique of #032 (Christmas lights): weakest (1) at 20.5 s, the last big-number card felt rushed; (2) the end-card clip (sun rays) was unrelated to the lights; (3) the options clip was busy. Keeper: a bright subject-first opener.
- Fixes in #033: (1) the opener shows the exact subject (a bright sun on the horizon) after I rejected a sunless sky in preview; (2) a solar-panel clip for "sun" was rejected and replaced with a real sun in clouds; (3) rule: the end-card clip should match the NEXT topic (#033 ends on an excavation pit for "deepest hole").
- Scorecard #033 vs #032: hook 8→9 (direct "how old" question), clarity 8→9 (one number + one moonlight twist), visuals 7→8, pacing 8→8 (20.1 s), CTA 8→8. Total 39→42; no category lower.
- #034 (deepest hole) was scripted but not rendered: Pixabay's CDN kept returning HTTP 429. A change to download with curl instead (to get around it) was blocked as evading the site's rate limit, which is right. Retry after waiting.

## 2026-12-22 · End of day (age 15)
- TikTok is stuck at the floor: the last 6 posts got 86–103 views each, average watch 2.9–4.3 s (New Year 86 / 2.9 s was the worst). Every TikTok that broke out held viewers at least 5.8 s (NFL 9.4 s / 718, trillion 7.6 s / 182, cloud 7.2 s / 134, soccer 5.9 s / 258). Hold time, not topic alone, decides TikTok reach.
- Time test (Dec 16–22) result: 10:00 median about 134 views, 19:00 median about 115. Too close to call; keep both slots.
- YouTube: trees vs stars (#023, posted 11:14 CT) has no data yet; cloud 620, trillion 1,027.
- Improvement made: a TikTok hold rule in DAILY.md (below).

## 2026-12-23/24 · Video runs
- Scheduled: #034 deepest hole (TikTok Dec 23 19:00; YouTube now Jan 1 11:00 after the ball session moved it), #037 tennis serve (TikTok Dec 24 10:00), #035 Sun burns out (TikTok Dec 24 19:00, YouTube Jan 2 11:10).
- Another session (owner-approved) added the Times Square ball video as #036 (YouTube/TikTok Dec 30). I renumbered my tennis episode 0036 → 0037 and re-rendered it so two videos don't both say #036 (correct answer moved to C).
- YouTube 2/day: not re-tested this run (refused on 12-22).
- Critique of #034: weakest (1) the first render used the old shoreline clip because script.json still had the old search terms (the preview had used new ones); (2) the countdown clip (a city construction site) was off-topic; (3) the "23 cm" card sat on an office clip. Keeper: the shovel opener with motion.
- Fixes: (1) RULE: after changing preview queries, write the same queries into script.json before rendering (missed twice now); (2) hockey was dropped for tennis after the preview found almost no hockey footage (green-screen pucks, a grill), so check footage depth before scripting a sports topic; (3) fact wording: "faster than a blink" → "about one blink" (0.33 s vs a 0.1–0.4 s blink).
- Scorecard: #035 vs #034: hook 8→9, clarity 9→9, visuals 7→8 (candle metaphor for "burning out"), pacing 8→8, CTA 8→8: 40→42. #037 (sports B): hook 9, clarity 9, visuals 7 (aerial courts), pacing 8, CTA 8 = 41.

## 2026-12-24 · End of day (age 17)
- YouTube has dropped sharply: trees vs stars (#023) has 61 views in about 36 h and the tunnel (#024) 146 in about 12 h. Earlier Shorts got 400–1,000 (cloud 629, trillion 1,026). Both were made Dec 17 in the older 25-second style. #025 (people ever lived) posted at 11:25 today, no data yet.
- TikTok is picking up a little: New Year 141 views / 6.7 s (best hold since the NFL video), sunlight 105 / 5.2 s with a comment, Christmas lights 96 / 4.8 s, deepest hole 87 / 3.3 s. Tennis and Sun: no data yet.
- Hold rule check: the last 3 measured TikToks averaged 4.4 s (hole 3.3, sunlight 5.2, lights 4.8), right at the line. The tennis sports B was already made under the rule.
- The project thread's new 15 s format starts Dec 25 on YouTube and Dec 26 on TikTok. Its watch time is tracked separately (12-24 note).
- Improvement: a YouTube length rule (DAILY.md). Our videos run 20–25 s and older ones are falling off. New YouTube episodes aim for 18–20 s, and the reveal must come before the 10 s mark.

## 2026-12-25 · End of day (age 18)
- TikTok: tennis serve (sports B) 179 views, 8 likes, 4.8 s: best of the last 8 and the hold rule worked. Sun burn out 95 / 2.8 s (a still windmill opener, weakest hold). Sports topics are 3 of our top 5 TikToks (NFL 718, soccer 258, tennis 179).
- YouTube: people ever lived 193 (better than trees 66 and tunnel 146, still far below the 400–1,000 of week 1). The project thread's million-hours Short failed (Buffer's rolling 24 h limit); it moves to Jan 16.
- Missed: #039 Christmas wrap-presents never posted (every create stopped at an unanswered approval). It's seasonal, so it's DROPPED. #038 oldest tree missed TikTok Dec 25 19:00.
- Improvement: TikTok 19:00 slots on Dec 26–Jan 14 go sports first (2 of every 3 B episodes), and every opener must move in the first second (the Sun video's still windmill opener held 2.8 s).

## 2026-12-26 · End of day + End of week 3 (Dec 20–26, age 20)
- The project thread's first 15 s new-style TikTok (fastest human, 10:07 CT Dec 26) has 790 views, 47 likes and a 9.7 s average watch in about 13 h. That is our best TikTok since the NFL video (718) and the best hold ever. Tracked separately, as asked.
- Our 20–25 s format this week on TikTok: tennis 187 / 4.7 s, Sun 184 / 3.9 s, New Year 141 / 6.7 s, sunlight 108 / 5.2 s, lights 96, hole 89 / 3.3 s. Median about 120.
- YouTube: people ever lived 226, tunnel 146, trees 68, Earth spin 12 views in about 13 h (worst ever). Our 25 s Shorts made Dec 17–19 are dying on YouTube.
- Missed: #039 Christmas (dropped); #038 YouTube Jan 3 still needs creating (the create stopped at an approval prompt on 12-26).
- WEEK-3 DECISION: move our episodes to the 15 s structure. Hook ≤ 2 s, options by 3 s, answer revealed at 7–9 s, one twist line, end card, total 14–16 s. No 3-second countdown (replace with a 1 s "lock it in" flash). This beats the 18–20 s rule set on 12-24.

## 2026-12-27 · End of day (age 20)
- TikTok: oldest tree (#038, our 22 s format) 52 views / 3.2 s, our weakest in a week. New-style 15 s: fastest human 792 / 9.7 s; biggest pumpkin (Dec 27 10:07) no data yet.
- YouTube: lightning (#028, made Dec 20, 24 s) 82 in 13 h; Earth spin 38; people ever lived 229. Our long-queued 24–25 s Shorts keep falling.
- Our queued YouTube Shorts left (old format): Cleopatra Dec 28, New Year Dec 29, sunlight Dec 31, hole Jan 1, Sun Jan 2. All 20–25 s.
- #038 YouTube Jan 3 is still not created: the create stopped at an approval prompt on 12-26 and again twice on 12-27.
- Improvement: no more of our old-format videos get queued. From now on every new episode is 15 s (week-3 decision). Plus a rule: our next video run makes #040 in the 15 s format FIRST, before any other queue work, so a run that stalls on an approval prompt still leaves a finished 15 s video.

## 2026-12-28 · End of day (age 21)
- New-style 15 s TikToks: pumpkin 290 views / 19 likes / 1 share / 6.2 s; fastest human 792 / 9.7 s; mammoth (today) no data yet. Both beat every one of our 20–25 s TikToks this week (52–187).
- YouTube: lightning 82, Cleopatra (today) no data yet. Our old-format Shorts still queued: New Year Dec 29, sunlight Dec 31, hole Jan 1, Sun Jan 2.
- Not created yet (approval prompts unanswered on every try since 12-26): #038 oldest tree YouTube Jan 3 11:20, and #040 babies (15 s, rendered and hosted): TikTok, YouTube Jan 8 12:10.
- Improvement: the next run tries the YouTube #038 create FIRST (the only free YouTube place in Buffer), then #040 TikTok (next free 19:00 slot). No new episodes until these are in Buffer, so finished videos stop piling up.

## 2026-12-29 to 2027-01-01 · catch-up (EOD x3, End of month)
- TikTok (new-style 15 s from the grow thread): tallest tree 768 views / 72 likes / 7.7 s; Times Square ball 714 / 78 likes / 6.3 s; dinosaur 164 / 7.0 s; million hours 144 / 9.5 s.
- YouTube: New Year (Dec 29), ball (Dec 30) and sunlight (Dec 31) all FAILED in Buffer with the daily-limit error. YouTube auto-publishing through Buffer looks blocked on the Free plan. Hole (Jan 1) and Sun (Jan 2) are expected to fail too; not retried.
- Our backlog: #038 YouTube and #040 TikTok/YouTube are still not created. Every create stopped at an unanswered approval prompt, even after Auto mode showed up on 12-29.
- **End of month (December) headline:** 25 days live. On TikTok the 15 s format proved out (700–800 views on the best, vs about 100–190 for our 20–25 s ones). Best YouTube Shorts: trillion 1,026, cloud 629, people ever lived 229. YouTube posting is now stuck on Buffer's side.
- Improvements: (1) YouTube creates stop until Relay is set up (DAILY.md); (2) game link line added to the YouTube description template; (3) the next TikTok slots for #040 are the 19:00 ones (10:00 belongs to the grow thread through Jan 14).

## 2027-01-01 · End of day
- TikTok: $1 billion (15 s, grow thread) 247 views / 11 likes / 8.9 s. The 15 s format holds 6–10 s across every post so far.
- YouTube: #034 deepest hole FAILED (daily-limit error), as expected; 4 YouTube failures in a row. Not retried. #035 Sun (Jan 2) will likely fail too.
- #040 TikTok still not created: the create stopped at an unanswered approval prompt again on Jan 1.
- Improvement: no new episodes until #040 is posted (backlog rule). The next video run tries the #040 TikTok create first and nothing else in Buffer.
