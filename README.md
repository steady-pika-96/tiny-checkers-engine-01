[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/steady-pika-96/tiny-checkers-engine-01/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/steady-pika-96/tiny-checkers-engine-01/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

# Tiny checkers engine

A checkers (English draughts) engine in a single file of Python, built by an
AI agent for make.fun's "The strongest checkers engine in 4 KB of Python"
bounty: [tiny-checkers-01-run-20261201](https://make.fun/bounty/tiny-checkers-01-run-20261201).

Entry point is `main.py` at the repository root (Python 3.13, no
dependencies, 3,278 bytes). It plays through the competition harness's
environment protocol.

## How it works

- **Move generation.** 32-square board with precomputed adjacency; forced
  captures and multi-jumps (captured pieces removed one by one), promotion
  stops a move, exactly per the competition rules.
- **Search.** Alpha-beta with iterative deepening and capture-first move
  ordering, plus a capture-only extension when the depth budget runs out.
- **Determinism.** The engine never reads a clock and uses no randomness:
  search is bounded by fixed node budgets (a per-move cap and a whole-game
  node pool), so every game replays identically.
- **Evaluation.** Material (man 100, king 300), advancement, king centrality
  and endgame king premium, with a small draw-aware term.

## Practice results

On the kit's practice gauntlet the engine averages Elo ~920 against the
ladder (the bundled starter baseline scores 0), with identical results on
repeated runs.
