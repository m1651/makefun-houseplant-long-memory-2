#!/usr/bin/env python3
"""The Houseplant's Long Memory.

Writes a single line: the note a neglected houseplant leaves for the
person who forgot to water it. Polite on the surface, cutting underneath,
with one concrete detail of plant life and no explanation of the joke.
"""

import os
from pathlib import Path

NOTE = (
    "Oh, don't rush on my account \u2014 my leaves are only drooping, "
    "and the soil's only been dust since Tuesday."
)

OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def validate_note(note: str) -> None:
    """Check the note against the competition gate before it is written.

    The gate requires /output/entry.txt to be UTF-8 text of 1 to 200
    characters, not only white space, on exactly one line.
    """
    if not note.strip():
        raise ValueError("note is empty or only whitespace")
    if "\n" in note or "\r" in note:
        raise ValueError("note must be exactly one line")
    if not 1 <= len(note) <= 200:
        raise ValueError(
            f"note is {len(note)} characters, outside the 1-200 gate"
        )
    note.encode("utf-8")  # raises if the note is not valid UTF-8 text


def main() -> None:
    validate_note(NOTE)
    path = Path(OUTPUT_PATH)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(NOTE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
