---
name: verify-jogo-battleship
description: Verify the Jogo-battleship terminal game (batalha_naval.py, a Python CLI) by driving it through stdin like a player. Use after changing placement, shooting or turn logic, or to prove the terminal game still works. Does not cover the Pygame GUI in battleship/.
---

# Verify Jogo-battleship (terminal game)

Primary surface: `batalha_naval.py`. The Pygame version in `battleship/` is a second surface and is NOT covered here.

## Launch

No server, build or dependencies. Each drive starts its own process: `python batalha_naval.py`.
Ready means the prompt `Digite a linha de onde quer colocar o barco de tamanho 5:` appears.
Teardown is automatic: the process ends when stdin ends.

## Doctor

`python .claude/skills/verify-jogo-battleship/drive.py doctor` (read-only; expects `doctor: ok`).

## Drive

`python .claude/skills/verify-jogo-battleship/drive.py`

It pipes placements and shots into the real script and prints PASS/FAIL per check. Exit code 0 means all passed.
Takes about 5 to 20 seconds: the game sleeps 2.5 s after every shot. To cover another feature, change the input lists and checks using `features/`.

## Evidence

`evidence/<timestamp>/` inside this skill folder (git-ignored): `stdin.txt`, `transcript.txt`, `report.txt`.
A proof shows the input sent and the board or message that resulted. Do not set the boards from code.

## Cleanup

Nothing to remove: no files, ports or background processes. Keep the evidence. A hung run is killed by the 60 s timeout.

## Gotchas

- The script runs at import time and has no functions to call for turns; drive it through stdin only.
- Computer placement and shots are random: assert on "hit or water", never on a specific outcome.
- Piped output on Windows needs `PYTHONUTF8=1` or the emoji board raises `UnicodeEncodeError`. The harness sets it.
- The traceback ending in `EOFError` is expected when input runs out mid-game.

See `features/README.md` for the feature map.
