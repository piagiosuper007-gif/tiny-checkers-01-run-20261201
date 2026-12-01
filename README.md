# Bitboard Blitz — tiny-checkers engine

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A 4 KB English-draughts (checkers) engine in a single Python file. 32-bit
bitboards, negamax alpha-beta with a transposition table, iterative deepening
to a fixed node budget (32,500 nodes/move), quiescence through all forced
captures, TT-move-first ordering, and the house piece-square tables with a
trade term. Fully deterministic: fixed node budget, no clock, no randomness.

Local practice trial-0: **Elo 1286** (5W-14D-5L over 24 games), draws vs the
nodes-125k (2022) and nodes-32k (1285) house levels, ~317 s per trial.

## Run

`main.py` speaks the competition protocol: it reads `MAKEFUN_ENV_URL`, plays
via `POST /game`, `/move`, `/resign`. Python 3.13 stdlib only.

<sub>Entered on [make.fun](https://make.fun/?ref=f68xw5ge&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
