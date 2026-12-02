#!/usr/bin/env python3
"""Adulthood, Reviewed in One Sentence — make.fun entry.

Writes a single one-sentence product review of being an adult to
/output/entry.txt. Deterministic, standard library only.
"""

import os

ENTRY = (
    "Excellent quality, terrible value: you pay with your knees, "
    "your sleep, and every Sunday evening, forever."
)


def main() -> None:
    output_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
