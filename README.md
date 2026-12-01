# Tiny Checkers — a 4 KB checkers engine

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/fikrichn/tiny-checkers-01/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/fikrichn/tiny-checkers-01/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

Tiny Checkers is a complete English draughts engine that lives in a single `main.py` under the 4,096-byte cap, written in pure Python 3.13 with no dependencies beyond the standard library. It plays full games — compulsory captures, multi-jumps, crowning, and the 40-ply no-capture draw — against the contest environment over its HTTP protocol, asking for a game, answering each position with a move, and resigning only if the protocol itself breaks down.

Inside, the engine runs a negamax alpha-beta search with iterative deepening. Instead of a clock it spends a fixed budget of 10,000 nodes per move, which makes play perfectly reproducible: the same position always yields the same move, so games replay exactly. A transposition table keyed on the position, the side to move, and the no-capture ply count recycles work between depths, and only a depth that finishes inside the budget is allowed to replace the current best move.

At the horizon, a quiescence search keeps following forced captures — in checkers a capture is never optional, so the engine never stands pat while one is on the board — until the position settles. What remains is scored with a plain material evaluation: a man is worth 100 plus a small bonus for each row it has advanced, and a king is worth 300.

Licensed under the MIT License — see `LICENSE`.
