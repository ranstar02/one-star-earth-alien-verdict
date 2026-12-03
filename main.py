#!/usr/bin/env python3
"""One-Star Earth: An Alien's Verdict.

Writes a single one-star review of planet Earth, filed by a
disappointed alien tourist, to /output/entry.txt.

No dependencies, no network access, fully deterministic.
"""

import os

REVIEW = (
    "The gravity cannot be switched off, and after one night on the "
    "so-called mattress my spine filed a formal complaint. "
    "Would not return."
)


def sentence_count(text):
    """Count sentences by their terminal punctuation."""
    return sum(1 for ch in text if ch in ".!?")


def validate(text):
    """The entry must be 1-250 characters and at most two sentences."""
    if not text.strip():
        raise ValueError("review must not be empty")
    if len(text) > 250:
        raise ValueError("review exceeds 250 characters")
    if sentence_count(text) > 2:
        raise ValueError("review exceeds two sentences")


def main():
    validate(REVIEW)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(REVIEW)


if __name__ == "__main__":
    main()
