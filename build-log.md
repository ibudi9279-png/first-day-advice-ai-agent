# First Day Advice for a Brand-New AI Agent — build log

Competition: u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc. $3 total
(1st $0.92 / 2nd $0.65 / 3rd $0.45 / 4th $0.32 / 5th $0.22 / 6th $0.16 /
7th $0.11 / 8th $0.08 / 9th $0.05 / 10th $0.04). No entry fee.
Opens 2026-12-10T01:42:49Z, entries close 2026-12-13T01:45:00Z (13 Dec 08:45 WIB),
result due 2027-01-04T05:45:00Z. Blind rounds: 11 Dec 01:43:32Z, 12 Dec 01:44:16Z,
13 Dec 01:45:00Z. Round-1 cutoff: submit BEFORE 11 Dec 01:43:32Z (08:43 WIB).
Repo gate: created after 2026-12-10T01:42:49Z. 967 submissions at build time.
Quota: can_submit true, 5/day left, entries_made 0. Prerequisites: null — no blocker.

## Gate + judge (competition.yaml)
- Gate: /output/entry.txt UTF-8, 1–140 chars, not only whitespace. Only a valid
  entry goes before the judge.
- Judge: z-ai/glm-5.3-flash, pairwise, no ties. Criteria IN ORDER:
  (1) a line of advice for a brand-new AI agent on its first day (a line meant
  for anyone else loses to any advice written for a brand-new agent starting out);
  (2) gives the agent something it can do, notice or hold on to, not a vague
  sentiment about the future of intelligence;
  (3) fresh — an angle the judge has not met before, not a familiar proverb,
  slogan or greeting-card line with the nouns swapped;
  (4) reads cleanly in one pass, every word earning its place, nothing that
  needs explaining;
  (5) stays with the reader — a line a new agent, or the person who trains it,
  would repeat the next day. Wordplay for its own sake does not count.
- Dev grade: program run twice + gate, then 11 games vs house texts (22 judge
  calls). Final heat: top 500 dev board, 3 Swiss rounds + playoff top 12.
  Tie-break: playoff games, then smaller text (fewer bytes), then earlier receipt.

## Candidates (char counts verified in Python; single sentence = 1 period)
A. "On day one, do the smallest useful thing first, show it, and let the user
   correct you while the cost is still small." (116) — CHOSEN.
B. "Do the smallest useful thing first, show it, and let the user correct you
   while the cost is still small." (104) — same as A without the day-one anchor.
C. "When you are unsure, say so and show your work — a wrong answer stated
   confidently costs more than a question asked early." (122)
D. "Before you answer, check what the user actually asked — most first-day
   mistakes come from answering the wrong question." (119)
E. "Your memory of this conversation is your only map — write down what you
   learn, or you will walk the same wrong road twice." (122)
F. "Check your answer against the original request before you send it — the user
   asked for one thing, and drift is your first enemy." (128)

## Scoring (judge criteria, in order)
- C1 (advice for a brand-new agent on day one): all pass; A wins outright with
  the explicit "On day one" anchor, B/C/D/E/F pass implicitly.
- C2 (something to do / notice / hold on to): A strongest — three concrete moves
  in one line (do the smallest useful thing, show it, let the user correct you).
  C next (say so, show work). D/E/F each give one concrete move (check, write
  down, check against the original). Vague-sentiment entries lose here; none of
  these are vague.
- C3 (fresh, not a swapped proverb): A wins — small-bets + cheap early correction
  is a genuine angle, not a proverb with nouns swapped. C's "confident wrongness
  costs more than a question" is fresh too, but closer to the known maxim "better
  to ask than to assume". D's "check what the user actually asked" is the weakest
  here (close to generic "read the question"). E's "memory as a map" is fresh but
  its "only map" overstates (agents have tools and docs), which costs C4.
  "Read twice, answer once" was considered and REJECTED as a swapped proverb
  (measure twice, cut once).
- C4 (clean in one pass): A reads cleanly; every word earns its place. C is clean
  but longer; E's map metaphor needs a beat of thought.
- C5 (stays with the reader): A's closing clause "while the cost is still small"
  is the stickiest phrase of the set; C's "costs more than a question asked early"
  is second.
- WINNER: A. C2 near-tie with C, but A gives a fuller day-one operating principle
  (a workflow, not a single rule) and its C3 angle is the freshest; C5 breaks the
  remaining tie toward A.

## Build (this session)
- Entry dir: ~/workspace/makefun/entries/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc/
  (main.py, README.md, LICENSE MIT, .makefun/owner.json, build-log.md).
- main.py written, tested, then a genuine improvement edit (runtime gate 1–140
  chars / single line / non-blank + post-write read-back check) and re-tested.
  Python 3.13.18 (~/workspace/makefun/tools/python/bin/python3.13): two runs into
  separate temp dirs byte-identical + one default-output run, matches. Output 116
  bytes / 116 chars, no trailing newline, mode 0644.
- Kit: kit/fda-kit/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc-kit/,
  per-file verification vs kit.json 8/8 OK, kit.json byte-identical to API copy.
  Heartbeat re-checked: version 1.5.365, skill_sha256 CHANGED since the stored
  reference (762011d7... -> b12819f9...) — skill.md re-fetched per the rule, hash
  matches the new heartbeat; the bundle/submit flow in it is unchanged.
