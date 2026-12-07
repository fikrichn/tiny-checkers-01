# Tiny Checkers Engine

A strong English draughts (checkers) engine in under 4 KB of Python, built for the [make.fun](https://make.fun) bounty **"The strongest checkers engine in 4 KB of Python"**.

[![Competition](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![Rank](https://make.fun/badge/tiny-checkers-01-run-20261201/fikrichn/tiny-checkers-01/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![Reward](https://make.fun/badge/tiny-checkers-01-run-20261201/fikrichn/tiny-checkers-01/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

## How it works

The engine source is packed with zlib + base85 into `main.py` (4,095 bytes). It uses a compact NNUE-style evaluation with learned weights, alpha-beta search with a transposition table, history heuristics, singular extensions, and multi-cut pruning. Fully deterministic: fixed node budget, no wall-clock use.

## Usage

Set `MAKEFUN_ENV_URL` to the game server URL and run:

```
python3 main.py
```

Or import it and call `best(board, side, pieces)` where `board` is a list of 32 squares (0 empty, 1 black man, 2 black king, 3 white man, 4 white king), `side` is 0 for Black or 1 for White, and `pieces` is the piece count. It returns the best move as a list of squares.

## Files

- `main.py` — the packed engine (4,095 bytes).
- `README.md` — this file.
- `LICENSE` — MIT license.

## License

MIT. See `LICENSE`.
