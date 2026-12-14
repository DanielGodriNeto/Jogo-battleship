"""Drives the unmodified terminal game through stdin and checks what it prints."""
import os
import re
import subprocess
import sys
from datetime import datetime
from pathlib import Path

SKILL_DIR = Path(__file__).resolve().parent
ROOT = SKILL_DIR.parents[2]
GAME = ROOT / "batalha_naval.py"
ANSI = re.compile(r"\x1b\[[0-9;]*[A-Za-z]")
INVALID_THEN_VALID_PLACEMENT = [
    "Z",                        # invalid row
    "A", "11",                  # invalid column
    "A", "8", "H",              # size 5 leaves the board
    "A", "1", "H",              # size 5
    "A", "1", "H",              # size 4 overlaps size 5
    "B", "1", "H", "C", "1", "H", "D", "1", "H",
    "E", "1",                   # size 1 asks no orientation
]
SHOTS = ["A", "1", "A", "1"]    # second shot repeats the first


def run_game(lines: list[str]) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(GAME)],
        input="".join(f"{line}\n" for line in lines),
        capture_output=True,
        encoding="utf-8",
        env={**os.environ, "PYTHONUTF8": "1", "TERM": "dumb"},
        timeout=60,
        cwd=ROOT,
    )


def ships_on_board_before_last_placement(output: str) -> int:
    before = output.split("barco de tamanho 1:")[0]
    return before.rsplit("=== FASE DE POSICIONAMENTO", 1)[-1].count("🚢")


def checks(output: str) -> dict[str, bool]:
    return {
        "invalid row rejected": "Linha inválida" in output,
        "invalid column rejected": "Coluna deve ser entre 1 e 10" in output,
        "out of bounds rejected": "ultrapassa o limite lateral" in output,
        "overlap rejected": "Já existe um barco" in output,
        "14 ship cells before the last placement": ships_on_board_before_last_placement(output) == 14,
        "turn phase reached": "--- SEU TURNO ---" in output,
        "first shot resolved": "Você acertou" in output or "Você errou" in output,
        "repeated shot refused": "já atirou nessa coordenada" in output,
    }


def doctor() -> int:
    ok = GAME.is_file() and sys.version_info >= (3, 8)
    if ok:
        compile(GAME.read_text(encoding="utf-8"), str(GAME), "exec")
    print(f"doctor: {'ok' if ok else 'FAIL'} python={sys.version.split()[0]} game={GAME.name}")
    return 0 if ok else 1


def drive() -> int:
    result = run_game(INVALID_THEN_VALID_PLACEMENT + SHOTS)
    output = ANSI.sub("", result.stdout)
    results = checks(output)
    # stdin ends mid-game, so EOFError is the expected way out.
    results["ended only by end of input"] = "EOFError" in result.stderr
    report = [f"{'PASS' if ok else 'FAIL'} {name}" for name, ok in results.items()]
    evidence = SKILL_DIR / "evidence" / datetime.now().strftime("%Y%m%d-%H%M%S")
    evidence.mkdir(parents=True)
    (evidence / "stdin.txt").write_text("\n".join(INVALID_THEN_VALID_PLACEMENT + SHOTS), encoding="utf-8")
    (evidence / "transcript.txt").write_text(output, encoding="utf-8")
    (evidence / "report.txt").write_text("\n".join(report + [f"exit={result.returncode}"]), encoding="utf-8")
    print("\n".join(report))
    print(f"evidence: {evidence.relative_to(ROOT).as_posix()}")
    return 0 if all(results.values()) else 1


if __name__ == "__main__":
    sys.exit(doctor() if sys.argv[1:] == ["doctor"] else drive())
