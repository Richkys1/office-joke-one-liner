"""One-sentence office joke entry.

Writes a single original office-life joke to /output/entry.txt,
exactly one sentence, under 200 characters.
"""

from pathlib import Path

JOKE = (
    "Management replaced our dead office plants with a poster of plants "
    "and called it a wellness initiative."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(JOKE, encoding="utf-8")


if __name__ == "__main__":
    main()
