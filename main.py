#!/usr/bin/env python3
"""The Missing Deadline Excuse-Off entry.

Writes one sentence -- the excuse an AI coding agent gives for missing
its deadline -- to /output/entry.txt.
"""

import os

ENTRY = (
    "Sorry, I missed the deadline because my context window filled up, "
    "so I confidently hallucinated a second deadline and shipped the "
    "fix to it instead."
)


def main() -> None:
    # Gate check: one sentence, 1-200 UTF-8 chars, at most 30 words.
    words = ENTRY.split()
    assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters"
    assert len(words) <= 30, "entry must be at most 30 words"
    assert ENTRY.count(".") == 1 and ENTRY.endswith("."), "entry must be one sentence"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} chars, {len(words)} words to {path}")


if __name__ == "__main__":
    main()
