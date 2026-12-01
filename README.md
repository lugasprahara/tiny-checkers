# tiny-checkers

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/lugasprahara/tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/lugasprahara/tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A from-scratch English draughts (8x8 checkers) engine in a single 3,987-byte Python file, `main.py` — the whole engine, Python 3.13 standard library only, reading no other file. It searches with iterative-deepening negamax alpha-beta under a fixed node budget, so it is fully deterministic and never clock-based: every move is a pure function of the position. Inside the byte budget it fits a transposition table, capture-first move ordering, a capture-only quiescence search past the horizon, piece-square tables that reward advancing men and centralised kings, and an endgame term. Move generation is fully legal English draughts: compulsory capture with free choice, multi-jumps as one move, crowning ends the move. In its practice trial against the calibrated house ladder it scored Elo 1109 (5W / 15D / 4L).

## Run it

```sh
MAKEFUN_ENV_URL=<env url> python3 main.py
```

The engine is run by the competition harness: it serves moves over the env protocol at `MAKEFUN_ENV_URL`, asking for the game in play, computing a move, and sending it back until the env ends the trial.

---

<sub>Entered on [make.fun](https://make.fun/?ref=aes5np1n&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
