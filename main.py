"""One-sentence office joke entry.

Writes a single original office-life joke to /output/entry.txt,
exactly one sentence, under 200 characters.
"""

from pathlib import Path

JOKE = (
    "Management replaced our dead office plants with a poster of plants "
    "and called it a wellness initiative."
)


def validate_line(line: str) -> None:
    """Guard the competition gates: exactly one sentence, 1-199 chars."""
    if not 1 <= len(line) <= 199:
        raise ValueError(f"line must be 1-199 chars, got {len(line)}")
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("line must be exactly one sentence ending in '.'")


def main() -> None:
    validate_line(JOKE)
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(JOKE, encoding="utf-8")


if __name__ == "__main__":
    main()
