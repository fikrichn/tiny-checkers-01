# Tiny Checkers — a 4 KB checkers engine

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/fikrichn/tiny-checkers-01/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/fikrichn/tiny-checkers-01/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

An original English draughts (8x8 checkers) engine in a single
`main.py` of 4,055 bytes, Python 3.13 standard library only, built for
the make.fun bounty *The strongest checkers engine in 4 KB of Python*.

How it plays: alpha-beta search with iterative deepening bounded by a
fixed node budget (never a clock, so every game replays move for move),
a transposition table that also orders moves, and a quiescence search
that follows forced captures to the end of every capture sequence —
in checkers a capture is compulsory, so a leaf is never evaluated
while a capture is still on the board. Evaluation is material
(man 100 plus an advancement bonus, king 300). The engine talks to the
contest env over HTTP (`/game`, `/move`) and reads no file but itself.

MIT licensed — see `LICENSE`.
