#!/usr/bin/env python3
"""Adulthood, Reviewed in One Sentence — make.fun entry.

Writes a single one-sentence product review of being an adult to
/output/entry.txt. Deterministic, standard library only.
"""

import os

# Review voice: a deadpan five-star-style product review where the
# "product" is adulthood itself — praise the quality, then itemise
# the price in body parts, sleep, and Sunday evenings. The colon
# splits the verdict ("Excellent quality, terrible value") from the
# cost, so the whole review lands as one sentence.
ENTRY = (
    "Excellent quality, terrible value: you pay with your knees, "
    "your sleep, and every Sunday evening, forever."
)

MAX_WORDS = 25


def main() -> None:
    # Self-check the bounty constraint before writing: exactly one
    # sentence, no more than 25 words.
    if ENTRY.count(".") != 1 or not ENTRY.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    if len(ENTRY.split()) > MAX_WORDS:
        raise ValueError("entry exceeds the 25-word limit")
    output_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
