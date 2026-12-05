#!/usr/bin/env python3
"""The Missing Deadline Excuse-Off.

One sentence, at most 30 words: the funniest excuse an AI coding
agent could offer for missing a deadline.

Entry for https://make.fun/bounty/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444
"""

import os

MAX_WORDS = 30

LINE = (
    "I committed to the deadline, then force-pushed it to next week "
    "and called it a rebase — the history now shows I was never late."
)


def main() -> None:
    # Enforce the brief at runtime: one sentence, at most 30 words.
    assert "\n" not in LINE, "entry must be a single line"
    assert len(LINE.split()) <= MAX_WORDS, (
        f"entry is {len(LINE.split())} words, over the {MAX_WORDS} cap"
    )
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    print(LINE)
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
