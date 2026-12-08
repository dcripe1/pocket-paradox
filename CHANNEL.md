# Pocket Paradox — channel bible

**One-line pitch:** One mind-bending puzzle a day: you guess before the countdown, then get the surprising answer explained in under a minute.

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

## Topics (any genre that fits the guess-then-reveal pattern)
Probability and statistics paradoxes, geometry surprises, logic puzzles and riddles, counting and big-number shocks, physics intuition traps, everyday-life math (money, sports, games), language and perception puzzles, famous paradoxes told freshly.
Avoid: anything unverifiable or that depends on "fun facts" with weak sources, medical or financial advice, politics, real people, other creators' puzzles copied word-for-word. Classic puzzles are fine, but write every script in our own words with our own framing.

## Accuracy
Every number on screen must be checked (do the math in Python before rendering). If a puzzle has a famous "gotcha" ambiguity (Monty Hall host rules, boy-or-girl wording), state the rules explicitly in the setup.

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
- Until there are 14 published episodes, rotate categories evenly; data is too thin to act on.
