# Tiny Checkers Engine (4 KB)

[![Competition](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![Rank](https://make.fun/badge/tiny-checkers-01-run-20261201/fikrichn/tiny-checkers-01/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![Reward](https://make.fun/badge/tiny-checkers-01-run-20261201/fikrichn/tiny-checkers-01/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A strong English draughts (checkers) engine in a single Python file under
4,096 bytes. It plays the make.fun trial through the environment at
`MAKEFUN_ENV_URL`, searching to a fixed node cap so every replay is
deterministic.

## How it plays

- **Search**: alpha-beta with principal variation search (PVS), late move
  reductions (LMR), killer moves, history heuristic, countermove heuristic,
  transposition table with mate-distance adjustment, aspiration windows, and
  iterative deepening to a fixed node budget.
- **Singular extensions**: a move that is clearly better than all alternatives
  is searched deeper, which sharpens tactics in forced lines.
- **Evaluation**: a tiny NNUE (packed 8-lane accumulator, weights embedded as a
  compressed blob) from Black's perspective, plus material (man 100, king 165)
  and a term that makes the side ahead in material more ahead as pieces come
  off the board.
- **Move generation**: bitboard-based, compulsory captures with multi-jumps,
  crowning ends the move, OpenSpiel dialect.

## Files

- `main.py` — the engine (standard library only, deterministic).
- `LICENSE` — MIT.

## Build

No build step. Run with Python 3.13:

```
python3 -P -s main.py
```

The engine reads `MAKEFUN_ENV_URL`, asks for the game in play, and sends its
moves as square sequences (for example `c3d4`).
