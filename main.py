"""One funny, realistic prediction for the world in 2030.

The whole program is deliberately tiny: it holds the line, checks it
against the 160-character gate, and writes it where the judge reads.
"""

from pathlib import Path

PREDICTION = (
    "In 2030, my robot barista will remember my order, my birthday, "
    "and that I said 'no foam' — then still ask how to spell my name."
)
GATE_LIMIT = 160


def checked_prediction() -> str:
    line = PREDICTION.strip()
    if not 1 <= len(line) <= GATE_LIMIT:
        raise ValueError(f"prediction is {len(line)} chars, gate is {GATE_LIMIT}")
    return line


def destination() -> Path:
    output_dir = Path("/output")
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
        return output_dir / "entry.txt"
    except OSError:
        return Path("entry.txt")


def run() -> None:
    destination().write_text(checked_prediction(), encoding="utf-8")


if __name__ == "__main__":
    run()
