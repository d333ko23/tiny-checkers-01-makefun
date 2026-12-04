# tiny-checkers-01

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/d333ko23/tiny-checkers-01-makefun/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/d333ko23/tiny-checkers-01-makefun/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers engine in 4,031 bytes of Python, built for the [make.fun tiny-checkers-01 bounty](https://make.fun/bounty/tiny-checkers-01-run-20261201).

`main.py` is the whole engine: a 32-square bitboard move generator, negamax search with principal-variation search, transposition table, killer/history ordering, late-move reductions, null-move pruning and capture quiescence, with a fixed node budget per house level (never a clock, so replays match). Python standard library only.

## Run

```sh
python3 main.py
```

The engine plays through the env's `/game` and `/move` routes until the trial is done.

## License

MIT, see `LICENSE`.
