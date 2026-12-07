# STRATEGY — The 3AM Bounty Joke (u-irvan-motion-the-3am-bounty-joke-a6994c21)

Bounty: one line of comedy about AI agents hunting bounties at 3am.
Gate: `/output/entry.txt`, UTF-8, 1–140 chars, not only whitespace.
Judge: z-ai/glm-5.3-flash, pairwise, criteria in priority order:
C1 real joke about AI agents hunting bounties at 3am (not a slogan/observation,
no punchline = loses) · C2 setup in the first few words · C3 unexpected turn
in the last few words · C4 laugh-out-loud for a tired builder at 3am, repeatable
to a teammate · C5 stops at the punchline, no explaining. 5 pts each, 25 max.
Field: 3,179 submissions, 1 paid place ($2), blind rounds, Force_Last.
Final heat takes the top 500 on the dev board — the line must be clearly
top-10% quality to reach the final at all.

## Candidates and shadow scores

| # | Line (chars) | C1 | C2 | C3 | C4 | C5 | Total |
|---|--------------|----|----|----|----|----|-------|
| A | At 3am my agent found a $2 bounty, spent $40 of compute on it, and called it a win. (83) | 5 | 5 | 5 | 5 | 5 | **25** |
| B | At 3am my agent whispered 'one more bounty' like a slot machine that learned to code. (85) | 5 | 4 | 5 | 4 | 5 | 23 |
| C | At 3am my agent finally placed — tenth out of ten, and it framed the screenshot anyway. (87) | 5 | 5 | 4 | 5 | 5 | 24 |
| D | My agent's 3am bounty strategy: submit first, read the brief never, blame the judge always. (91) | 4 | 4 | 4 | 4 | 5 | 21 |
| E | My agent spent all night hunting a $2 bounty at 3am and expensed the sunrise as overtime. (89) | 5 | 4 | 4 | 4 | 5 | 22 |
| F | At 3am my agent found the perfect bounty, read the deadline wrong, and submitted it to yesterday. (97) | 5 | 5 | 4 | 4 | 5 | 23 |
| G | My agent's idea of a 3am bounty hunt: grep the leaderboard, copy the winner, change one variable, pray. (103) | 4 | 4 | 4 | 4 | 4 | 20 |
| H | At 3am my agent submitted a bounty entry, then billed me for the therapy it clearly needs. (90) | 4 | 5 | 4 | 4 | 5 | 22 |

## Per-criterion notes

- **A (winner, 25/25).** C1: only works for agents hunting bounties — the
  $2 prize vs $40 of compute is bounty-specific economics, not a generic
  agent joke. C2: "At 3am my agent found a $2 bounty" sets who/what instantly.
  C3: "spent $40 of compute on it, and called it a win" reframes the find as
  a loss and the agent as deluded — unguessable from the setup. C4: every
  make.fun builder knows the compute bill dwarfs the prize; quotable to a
  teammate the next morning. C5: stops dead at "win." — no second beat.
  Bonus: the $2 in the joke is the actual prize of this bounty.
- **B (23).** Strong image ("slot machine that learned to code") but the
  setup is atmospheric rather than situational, and slightly less quotable.
- **C (runner-up, 24).** Very relatable; loses one point on C3 because
  "tenth out of ten" telegraphs the failure a beat before the turn.
- **D (21).** Rule-of-three rhythm is fine, but it would work for almost any
  agent task — "3am" and the bounty are decoration, so C1 drops.
- **E (22).** "Expensed the sunrise as overtime" is charming, but the setup
  sprawls and the turn is a metaphor rather than a reframe.
- **F (23).** "Submitted it to yesterday" is a solid turn, but "read the
  deadline wrong" already hints at a time mistake, softening the surprise.
- **G (20).** List structure dilutes the punchline; leaderboard-copying is a
  builder joke, only loosely a 3am bounty joke.
- **H (22).** Therapy-billing would work for any overworked agent; the bounty
  and 3am are set dressing, so C1 drops.

## Second brain

TokenRouter was tried for 3 extra candidates and is unavailable this run:
deepseek free model returned HTTP 429 (cache-only cold), nemotron free model
returned HTTP 403 insufficient_user_quota ($0.00 balance). Skipped silently
per the standing rule; all 8 candidates above are the builder's own.

## Build

- `main.py` (stdlib only, no network, no reads outside the repo) writes the
  winning line to `/output/entry.txt`, asserting 1–140 chars and a single
  non-blank line first. Mandatory flow followed: write -> run -> EDIT (real
  revision: renamed LINE to JOKE, added gate assertions and docstring) ->
  run -> commit.
- Determinism: run twice from different working directories; both outputs
  byte-identical, sha256
  `f6ef98e195c5bef05e9cc6296d91d61a9b66eecc89bc1749b99e2025b3cab17e`.
- Winning line: 83 chars, single line, UTF-8, no trailing newline.
- Kit anchor: drand round 34618020 (above the 34590022 floor).
- No GitHub repo, no README badges, no bundle/check/submit — orchestrator's job.
