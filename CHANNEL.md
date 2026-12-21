# Pocket Paradox — channel bible

**One-line pitch:** One mind-blowing everyday puzzle a day: you guess before the countdown, then get the surprising answer in under a minute. No maths degree needed.

**Why people come back:** Every episode is a small game. The viewer commits to a guess, and the payoff is always at the end, so watching to the end is built in. Getting it right (or wrong) gives them a reason to comment. The daily habit, the numbered episodes (#001, #002…) and the fixed "lock in your guess" countdown make it a ritual.

This is a standalone channel. It shares no files, branding, accounts or settings with Shortform Studio or any other project.

## Format (every episode)
| Beat | Time | Rule |
|---|---|---|
| Hook | 0–3 s | First words state an impossible-sounding situation. A visual is on screen from frame 1. No greeting, no channel name. |
| Setup | 3–12 s | Make the question concrete and give 2–3 answer options (A/B/C). At least one wrong option should be the intuitive one. |
| Countdown | 3 s | "Lock in your guess." + 3-2-1 ticks. Same every time; this is the brand moment. |
| Reveal | 1 line | State the answer plainly and vividly ("A cat walks right under it"). |
| Why | 10–20 s | The shortest honest explanation; one equation or one diagram per beat. |
| Twist / kicker | 1 line | The extra surprise that makes it shareable (e.g. "Earth's size never mattered"). |
| Outro | ≤ 4 s | "Did you guess it? Follow for a new paradox every day." |

Length: 28–45 s. Script: ~80–115 words. Cut every sentence that doesn't move toward the answer.

## Topics: everyday, trendy, mainstream (not "math class")
The audience is everyone scrolling, not maths fans. Each episode should feel like a mind-blowing fact you'd send to a friend, not a lesson.
Priority topic lanes (rotate them, then let the data pick winners):
1. **Money & choices:** "$1M now or a penny doubled for 30 days?", deals, tips, lottery-style odds, splitting bills.
2. **Everyday life mysteries:** why the other line always moves faster, why the elevator always comes the wrong way, why your friends seem more popular than you.
3. **Seasonal / what's trending this week:** tie the puzzle to the calendar (holidays, New Year, Super Bowl, Valentine's, exam season, summer travel). Check the date every run.
4. **Food, sports, games, travel:** pizza sizes, free throws, card shuffles, plane seats, dice games.
5. **Mind tricks & illusions:** perception puzzles you can show on screen, psychology surprises.
6. **Huge-number shocks:** time, space and size comparisons ("how long is a billion seconds?").
Use classic paradoxes only when they can be told through an everyday situation.
Avoid: anything unverifiable, medical or financial advice, politics, real people or brands as the subject, copying other creators' scripts.

**Every video is brand new.** Never remake, repost or copy an earlier Pocket Paradox video: no repeated topic, fact, script, hook line, title or footage clip. Improving means carrying the *lessons* forward (better hooks, pacing, visuals, captions, sound) into a fresh topic. Check `state/log.json` before choosing a topic and reject anything already covered.

## Tone
- Talk like a friend sharing something wild, not a teacher. Short, punchy sentences. Contractions. Second person ("you").
- Hooks are a bold situation or a choice: "Would you take...", "This shouldn't be possible...", "Your brain is lying to you about...". Never start with "Today we..." or a definition.
- No made-up statistics such as "99% of people get this wrong". "Most people guess..." is fine.
- Maths stays behind the scenes: show the idea with real footage and simple visuals and analogies. **At most one short equation scene per episode**, and only if it's the clearest way. Never show more than one formula on screen.
- The twist line should be the shareable one ("so your friends really are more popular than you").
- TikTok captions can use casual phrasing and trending tags (#fyp is fine); YouTube titles stay clear and honest.

## Accuracy
Every number on screen must be checked (do the math in Python before rendering). If a puzzle has a famous "gotcha" ambiguity (Monty Hall host rules, boy-or-girl wording), state the rules explicitly in the setup.

## Disputed numbers (added 2026-12-14)
When good sources disagree, show an honest range ("1–3 miles"), cite the spread in the description, and put the shock on a solid, well-sourced stat instead. Never pick the most dramatic single figure.

## Titles
Titles must promise exactly what the video delivers, and the video must answer it. Pattern: concrete situation + the question. ≤ 60 characters where possible. No clickbait the video doesn't pay off, no ALL CAPS, at most one emoji (prefer none).
Good: "Add 1 Meter of Rope Around Earth. How High Does It Lift?"
Bad: "You WON'T BELIEVE this math 🤯🤯"

Description: 1–2 sentence teaser, the short math, "New puzzle every day. Guess before the countdown ends.", hashtags (#Shorts plus 3–4 topical ones), and the credit line:
`Narration voice: Kokoro TTS (Apache-2.0). Visuals and music made for this channel.`

TikTok caption (`tiktok_caption` in script.json): one line restating the hook, then "Guess before the countdown 👇" and 4–5 hashtags (no #Shorts). TikTok posts are always labelled AI-generated.

Platforms: YouTube Shorts (Pocket Paradox, @PocketParadoxv) and TikTok (@pocketparadoxx), same video, same time.

## Look and sound
- Deep navy/purple gradient with faint stars, gold (#FFCD3C) for answers, cyan (#5AC8FF) for diagrams, Inter font.
- Header: "POCKET PARADOX" + episode number. Gold progress bar across the top.
- Burned-in captions, 1–3 words at a time, white with black outline, lower third.
- Narrator: Kokoro TTS, voice `af_heart` at speed 1.08 (since episode 3). Piper LibriTTS speaker 72 is only a fallback. Never change the voice without a deliberate decision logged in `state/insights.md`.
- Every script sets `hook`: a short on-screen question shown for the whole first scene (for muted viewers).
- Captions highlight each word in gold as it is spoken. The reveal scene zooms in with a flash. Every scene has a slow camera push.
- Music: synthesized soft pad (generated per episode); tick on the countdown, chime on the reveal.

## Real footage (Pixabay)
- Any scene may set `"footage": "<search terms>"`. The pipeline downloads a matching real (filmed) Pixabay clip and plays it, darkened, behind that scene. Pixabay content is free for commercial use; no credit needed.
- Use footage on hook, setup, reveal and real-world example scenes (things you can film: Earth, crowds, coins, a birthday party, a basketball). Leave equation and diagram scenes on the plain background so the maths reads cleanly.
- Write concrete, photographic search terms: "house cat walking", not "cat"; "earth from space", not "planet". Aim for footage on 3–5 scenes per episode.
- The API key lives outside the repo (in `~/.pixabay_key` or the `PIXABAY_KEY` env var); never commit it. Without a key, renders fall back to the animated background automatically.

## Learning from the audience
Each daily run records the latest numbers per episode in `state/log.json` (views, likes, comments, shares when available). Every Sunday's run writes a short review to `state/insights.md`:
- Compare categories and hook types by views and engagement rate.
- Do more of the top 25%, test one new idea per week, retire patterns that underperform 3 times in a row.
- ~~Rotate categories evenly~~ (retired 2026-12-10, owner request + data).

## Comment prompt (added 2026-12-07)
Right after the reveal, one short line spoken and on screen that asks viewers to say what they guessed ("Did you say 1, 2 or 3? Be honest in the comments."). End the YouTube description and TikTok caption with a question too. Comments push Shorts; we had 0 on the first two videos. Use the `comment` visual (speech bubble + A/B/C chips) as the last scene.

## Opening rule (added 2026-12-08 EOD, from TikTok watch time)
Scene 1 is ONE big plain question on screen (a `title` card, no kicker, no banner), spoken in 10 words or fewer. The answer choices are on screen by about 3 s. Data: one-question opener held 10.5 s; busy openers held under 5 s.

## Hook banner rule (added 2026-12-08)
The hook banner is one line (≤ 26 characters) and says something different from the title card below it.

## Pacing rule (added 2026-12-08)
No single screen holds longer than ~4 s. Split long explanations into short scenes, and open on real footage, not a plain text card.

## Seasonal rule (added 2026-12-13 weekly review)
From Dec 14 to Jan 1, about 2 of every 7 episodes tie into the holidays or New Year (Santa, trees, snow, the ball drop). They still need 8+ on the checklist and must star a physical thing. Post a date-specific topic (e.g. the ball drop) 1–2 days before the date, never after.

## Subscribe end card (owner request 2026-12-14: more subscribers and engagement)
- Every episode ends with the comment scene plus `"next": "<next episode question>"` (from `state/next_up.md`) and a small red SUBSCRIBE pill (on by default in the pipeline).
- **Keep it uncluttered (owner 2026-12-14):** the end card has only 3 things: question bubble, NEXT UP line, SUBSCRIBE pill (no answer chips). The header is one quiet line. Never add stickers, arrows, extra text or anything over the footage scenes; the video itself is the focus.
- Spoken ending: "Got it right? Comment yes or no. Next up: <next topic>. Subscribe so you don't miss it."
- The header is one small line: "GUESS THE NUMBER #NNN".
- YouTube description: after "What did you guess? Tell us in the comments." add `New "Guess the Number" every day: subscribe so you don't miss one.`
- TikTok caption: the question plus "Comment your guess 👇" and 3 hashtags at most.
- Duration may run to 27 s because of the end card; keep the rest of the script tight.
- Give the end card soft, on-topic footage behind it (never a static dark screen) and keep its spoken line short ("Next up: <topic>. Subscribe so you don't miss it.").
- The last fact before the end card must be the most picture-able twist (e.g. "a full bathtub when it melts"), never a weaker number.

## Growth plan (owner: "do everything", 2026-12-15)
1. **Winner-style topics first.** Most episodes star a physical thing or time span with a huge number, like the top performers (#007 billion seconds, #010 soda can, #011 ants, #017 billion-dollar stack). Always a NEW fact, never a remake. See "Winner-style" in ideas.md.
2. **Opener A/B test.** Odd episode ids use opener A (a direct question: "How heavy is a snowman?"); even ids use opener B (a setup line, then the question: "Every hair on your head, added up. How long is it?"). Log `hook_style` A/B in log.json; compare 24 h YouTube views in each Sunday review and keep the winner.
3. **Easy comments.** The end-card bubble asks something anyone can answer in one word: "Got it right? Comment YES or NO." It replaces "Did you say X?".
4. **Weekly compilation (Sundays).** The Sunday 16:00 slot on BOTH platforms is the week's compilation (`pipeline/compile_week.py`: 16:9, all of the week's Shorts without their end cards, intro "pause and guess", outro "tell me your score + SUBSCRIBE"). YouTube: metadata type `regularVideo`, title "Guess the Number: Week N (Can You Get All 7?)". The owner approved this re-use of our own videos; it is the one exception to "never repost".
5. **TikTok time test (Dec 16–22).** The TikTok second slot moves from 16:00 to 19:00 CT for one week (the first slot stays at 10:00). Compare in the Dec 27 review; if neither slot reaches 100 views, cut TikTok effort to the minimum (keep cross-posting, no TikTok-specific work).
6. **Owner checklist** (remind once a week until done): channel picture + banner, description, one "All Guess the Number" playlist, reply to comments, report the subscriber count (state/subscribers.md).

## Popularity checklist (owner request 2026-12-10): every video must aim to be as popular as #007
Goal: every video pulls views like billion seconds (~1,000 YT views), WHATEVER the topic. Topics stay varied; never copy a topic or its math.
Why #007 (983 views) and #004 (470) beat the rest: anyone gets the question in 2 seconds, it uses a word everyone knows (billion, million, Moon), the answer is shocking (people guess days, it's 32 years), and the video is short (23 s) so people finish and replay it. #006 (3 views) had no number and no shock.
Before picking an idea, score it 0–2 on each, and only make ideas scoring 8+ out of 10:
1. **2-second question:** a 12-year-old gets it instantly, no maths words.
2. **Shock gap:** the common guess is off by 10× or more, or flips to the opposite.
3. **Thing you can hold or picture (updated 2026-12-11):** the question is about a real object or amount (soda can, pizza, paper, money, seconds, your heart). Abstract counting, orderings or probability puzzles score 0 here (card-shuffle #009: 80 YT views vs soda can 316). The opener footage must show that object.
4. **Title pull:** ≤ 7 words, a big familiar word, answer NOT in the title.
5. **Short + loop:** fits in 20–25 s with the last line flowing back into the first.
Log the score next to the idea in state/log.json ("pop_score"). After 3 days, compare pop_score with real views and adjust the checklist.

## Answer-position rule (owner, 2026-12-15: "the answer is almost always C, the biggest number; that defeats the purpose")
- The correct option ROTATES by episode id: id % 3 == 2 → A, == 0 → B, == 1 → C (#020 A, #021 B, #022 C, #023 A, ...). The options visual must carry `"correct": <index>`; make_short.py refuses to render if it doesn't match.
- The true answer must NOT be the biggest option most of the time. Use at least one decoy that is bigger than the truth (e.g. "to the Moon and back", "3 million years"), and on A days the truth is the smallest option (the "it's less than you think" twist, like the NFL episode).
- Decoys must be plausible and still in order of size, so the guess is a real choice. Never mark the answer before the reveal (`correct`, not `answer`, which highlights it).

## Topic bar (owner, 2026-12-15: "make questions more unique and broad, these are lame")
- Pick from the BROAD & UNIQUE bank in ideas.md first. Must pass: (1) anyone would ask it out loud; (2) the answer is surprising enough to repeat at dinner; (3) it's not niche (no single sport, holiday or body stat twice in a week).
- Vary the question FORMAT: never two "how many X fill/stack Y" or "in your life" episodes in a row; rotate how much / how long would it take / which is bigger / how many right now.

## Seasonal split (EOD 2026-12-15 data: Santa = 629 TikTok views vs ~100 typical)
- Until Dec 25, the daily TikTok-only "B" episode is a seasonal/trend topic from the SEASONAL / TREND bank (ideas.md); the YouTube "A" episode stays broad and evergreen. B episodes still follow the topic bar and answer rule, and tease next_up.md.

## No weak opener (EOD 2026-12-16: snowman, hook 4/5 → 2.6 s avg watch, worst of the week)
- The first 1.5 s must show the exact subject, close and clear. If the footage preview has no such clip, pick another topic from the bank; never ship a hook scored 4/5 because of a stock gap.

## Sports & famous-figure lane (EOD 2026-12-17: NFL 716 TikTok views / 9.4 s avg, Santa 637 / 7.3 s; everything else 70–120)
- On TikTok, the TikTok-only "B" episode alternates: seasonal (until Dec 25) one day, SPORTS / famous-figure the next (an athlete, a game, a famous person or character doing something you can picture). Keep the "less/more than you think" twist that made NFL work.
- YouTube "A" stays on the BROAD & UNIQUE bank. A sports topic may take the A slot if it scores higher on the popularity checklist.
- Check every sports number against an official or widely cited source (league tracking data, WSJ study); say "about" and give the source in the YouTube description.

## YouTube A-slot priority (EOD 2026-12-19: the time-scale format is #1 and #2 on YouTube; "your lifetime" walking got 14 views)
- At least every other YouTube A episode comes from the TIME-SCALE bank (how long ago / how long until / how long would it take, with a surprising history or picture twist).
- "Your lifetime" totals (steps, heartbeats, hair) are retired from YouTube; use them only on TikTok, and only with a strong picture payoff.

## Holiday lane after Christmas (weekly review 2026-12-20)
- Dec 26–31: the seasonal TikTok B episode switches to NEW YEAR topics (ball drop, midnight around the world, confetti, champagne, resolutions). From Jan 1 the B slot alternates sports / trend.
- Every holiday number needs a named source (Times Square Alliance, NASA, a study) in the YouTube description and "about" in the voiceover.
