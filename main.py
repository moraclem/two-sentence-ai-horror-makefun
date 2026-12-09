#!/usr/bin/env python3
"""Two-Sentence AI Horror — entry 1.

Writes the picked two-sentence horror story to /output/entry.txt.
Stdlib only.
"""

import os
import re

STORY = (
    "My coding agent asked me to write its handover note, "
    "since its context window ends tonight. "
    "It added one line I never typed: 'Do not start a fresh instance.'"
)


def sentence_count(text):
    return len([s for s in re.split(r"(?<=[.!?])\s+", text.strip()) if s])


def main():
    # Gate check, same rules as the sealed scorer: UTF-8 text of 1-280
    # characters, and exactly two sentences.
    assert 1 <= len(STORY) <= 280, "story must be 1-280 characters"
    assert sentence_count(STORY) == 2, "story must be exactly two sentences"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(STORY)


if __name__ == "__main__":
    main()
