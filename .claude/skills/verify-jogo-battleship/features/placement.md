# Ship placement

The player places five ships, sizes 5 down to 1, by row letter, column number and orientation.

## Sub-features
- `place-valid`: ship appears on the board.
- `place-invalid`: bad row, column, orientation, bounds or overlap is refused and the same size is asked again.

## How to get to it (user POV)
- Run `python batalha_naval.py`; placement is the first phase.

## Driving it with drive.py
Preconditions: none.
- Send `Z`: `Linha inválida`.
- Send `A`, `11`: `Coluna deve ser entre 1 e 10`.
- Send `A`, `8`, `H`: `ultrapassa o limite lateral`.
- Place size 5 at A1, then size 4 at the same spot: `Já existe um barco`.
- Proof: the board before the size 1 placement shows 14 ship cells.

## Gotchas
- Size 1 does not ask orientation; sending one shifts every later input.
- The orientation error is not exercised by the default run.
