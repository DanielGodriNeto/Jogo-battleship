# Computer turn and game end

After a player miss the computer shoots until it misses. The game ends when one side has no lives, then shows credits.

## Sub-features
- `pc-turn`: announced coordinate, hit or water.
- `game-end`: victory or defeat message and credits.

## How to get to it (user POV)
- Miss a shot; keep playing until a fleet is sunk.

## Driving it with drive.py
Preconditions: all five ships placed.
- Not asserted by the default run. To cover it, send all 100 coordinates and raise the timeout: expect `PARABÉNS` or `DERROTA` and `CRÉDITOS DO JOGO` (several minutes).

## Gotchas
- Never verified yet; treat as unproven until a full game is driven.
