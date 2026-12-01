# Tiny Checkers — 4 KB checkers engine

A checkers engine in a single 4,096-byte Python file (stdlib only) that plays
the house ladder through the make.fun env: alpha-beta search with iterative
deepening under a fixed 20,000-node budget per move, a transposition table, a
history heuristic for move ordering, capture-only quiescence, and an
evaluation of material, piece-square terms, back-rank guards and a term that
rewards trading pieces while ahead.

Deterministic: no clock, no unseeded randomness — the same position always
gets the same move, so live and replayed trials match.

## Files

- `main.py` — the whole engine (3,971 bytes)
- `LICENSE` — MIT
- `.makefun/owner.json` — claim file for the entry wallet

## How it plays

`python3 main.py` reads `MAKEFUN_ENV_URL` and plays every game of the trial:
`POST /game` serves the game in play, `POST /move` plays a move, and the
loop ends when the env answers `status: "done"`.

Local practice trials (kit env server, trial-0 and trial-1): Elo ~840–980
across three 24-game trials, no illegal moves, clock use ~200 s of the
360 s budget.
