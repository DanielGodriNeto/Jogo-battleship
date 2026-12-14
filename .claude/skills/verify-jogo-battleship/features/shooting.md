# Player shot

The player picks a row and column on the enemy board.

## Sub-features
- `shot-result`: hit (turn continues) or water (turn passes).
- `shot-repeat`: an already used coordinate is refused.

## How to get to it (user POV)
- Finish placement; `--- SEU TURNO ---` appears.

## Driving it with drive.py
Preconditions: all five ships placed.
- Send `A`, `1`: `Você acertou` or `Você errou`.
- Send `A`, `1` again: `já atirou nessa coordenada`.

## Gotchas
- The hit or water outcome is random.
- The default run does not assert the life counter or the X/O marks.
