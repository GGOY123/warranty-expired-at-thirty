"""Write one product review of being human to /output/entry.txt.

The review does its own star arithmetic: five stars for sunsets,
minus three because the brain replays a 2014 embarrassment at
night, landing on two. This pilot tests the rating-arithmetic
mechanism family after the warranty line measured at the 65th
percentile and the body-controls line swung between the 92nd and
77th percentiles across blind rounds.

The program validates the line against the bounty gate (one
sentence, at most 25 words, closing star rating, 1-180 characters)
before writing it, so a malformed entry fails loudly here instead
of at the scorer.
"""

import os
import re

MAX_CHARS = 180
MAX_WORDS = 25

ENTRY = (
    "Five stars for sunsets, minus three because my brain replays "
    "embarrassing moments from 2014 at night — 2 stars."
)


def validate(candidate: str) -> None:
    if "\n" in candidate or "\r" in candidate:
        raise ValueError("entry must be a single line")
    if candidate != candidate.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if not re.search(r"[1-5] stars?\.$", candidate):
        raise ValueError("entry must close with a 1-5 star rating")
    if candidate.count(".") != 1:
        raise ValueError("entry must be a single sentence")
    words = len(candidate.split())
    if words > MAX_WORDS:
        raise ValueError(f"entry is {words} words, over {MAX_WORDS}")
    chars = len(candidate)
    if not 1 <= chars <= MAX_CHARS:
        raise ValueError(f"entry is {chars} characters, outside 1..{MAX_CHARS}")


def main() -> None:
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    print(f"wrote {len(ENTRY.split())} words, {len(ENTRY)} characters")


if __name__ == "__main__":
    main()
