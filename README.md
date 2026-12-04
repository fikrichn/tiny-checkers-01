# Tiny Checkers — Packed-Lane NNUE Engine

[![Competition](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![Rank](https://make.fun/badge/tiny-checkers-01-run-20261201/fikrichn/tiny-checkers-01/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![Reward](https://make.fun/badge/tiny-checkers-01-run-20261201/fikrichn/tiny-checkers-01/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A complete checkers (English draughts) engine in a single Python file, built around a
bitboard negamax search with principal variation search (PVS), two-slot killer moves, a
history heuristic with aging, late-move reductions, aspiration windows and a
transposition table. The evaluation is a small neural network in the NNUE style: 128
perspective features feed 8 SCReLU hidden units, with the weights packed as 10-bit
lanes inside big integers and accumulated piece by piece; the white perspective is
handled by byte-reversal mirroring of the board, and a classical material anchor of
100 per man and 165 per king is added on top of the network output. The weights were
trained by distillation from a classical teacher engine, followed by WDL
(win/draw/loss) fine-tuning. The engine is fully deterministic — it searches a fixed
budget of 12,000 nodes per move and never consults a wall clock — uses only the Python
standard library, and plays its games through the make.fun environment HTTP protocol.

## Layout

- `main.py` — the whole engine: move generation, search, evaluation and the HTTP game loop.
- `.makefun/owner.json` — entrant wallet for the make.fun submission.

## Rules respected

- Single file, Python standard library only, well under the 4,096-byte limit.
- Deterministic: same position in, same move out — no randomness, no time-based cutoffs.
