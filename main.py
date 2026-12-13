#!/usr/bin/env python3
"""Your Fridge Light Saw Everything at 3 A.M. — one-line entry."""

import os

# Revision: first-person fridge-light voice and a harder final turn —
# the cat has given up denying crimes he did not commit.
LINE = (
    "I'm the fridge light at 3 a.m.: Maya's labeled lasagna, "
    "you mumble 'just leveling the corner,' cat blamed at breakfast "
    "— he's stopped denying your crimes."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
