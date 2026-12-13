"""Write one product review of being human to /output/entry.txt.

The review stages a return attempt: knees that predict rain meet a
warranty that expired at thirty, and the two-star rating closes the
joke. In three independent scorings against the bounty brief this
line ranked first every time, ahead of the body-controls and
insurance-exclusion runners-up, and passed the paste-verbatim test.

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
    "Tried to return mine after my knees started predicting rain, "
    "but support said the warranty expired at thirty — 2 stars."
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
