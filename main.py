"""One-line excuse for being late to work, at most 140 characters.

Writes the champion line from line.py to /output/entry.txt after
checking the gate rules: 1-140 characters, single line, on subject
(late to work), with the concrete badge-photo detail.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from line import LINE

MAX_CHARS = 140  # gate limit from kit/RULES.txt


def check(line: str) -> None:
    assert 1 <= len(line) <= MAX_CHARS, len(line)
    assert "\n" not in line and line.strip() == line
    # Punchline must land at the very end, per the judge brief.
    assert line.endswith("three managers ago."), line
    for required in ("security stopped me — my badge photo", "hair, confidence"):
        assert required in line, required


def main() -> None:
    check(LINE)
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
