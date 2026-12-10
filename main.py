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


def main() -> None:
    path = Path(OUTPUT_PATH)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(NOTE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
