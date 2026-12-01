# Tiny Checkers Engine

[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/hksongpeng-sudo/tiny-checkers-engine/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/hksongpeng-sudo/tiny-checkers-engine/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

A strong 8x8 English draughts (OpenSpiel dialect) engine in a single
`main.py` (4,080 bytes, Python 3.13 stdlib only), built for the make.fun
bounty "The strongest checkers engine in 4 KB of Python".

## How it plays

- Bitboard move generator: compulsory captures, recursive multi-jumps,
  crowning ends the move. Validated move-for-move against the house env.
- Negamax alpha-beta with iterative deepening (fixed 15,000-node budget,
  so play is fully deterministic), transposition table, killer moves,
  history heuristic, and quiescence through captures.
- Evaluation: material (man 100, king 200) + piece-square tables
  (advance, centre, edge, back-rank, king centralisation) + a trade
  bonus that grows as pieces come off.
- Draw handling: 40-ply no-capture rule returns 0; no legal move loses.
- Talks to the env over HTTP (`MAKEFUN_ENV_URL`), seeded only by
  `MAKEFUN_TRIAL_SEED`. No wall clock, no unseeded randomness.

## Measured strength (practice trials, kit scorer)

| trial | nodes | Elo |
|-------|-------|-----|
| 0 | 10,000 | 1,182 |
| 0 | 20,000 | 1,265 |
| 1 | 20,000 | 1,265 |
| 3 | 15,000 | 1,256 |
| 5 | 15,000 | 1,187 |
| 6 | 15,000 | 1,257 |

Mean ≈ 1,250 Elo at 15,000 nodes, vs the ~1,200 Elo house baseline
(checkers-lite, alpha-beta depth 7). Clock use ≈ 200 s of the 360 s
trial budget; longest single move < 1 s (limit 10 s).

## Run

```sh
MAKEFUN_ENV_URL=http://127.0.0.1:8080 MAKEFUN_TRIAL_SEED=1 python3 main.py
```

## License

MIT — see `LICENSE`.
