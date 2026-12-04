#!/usr/bin/env python3
"""Write the excuse entry to /output/entry.txt.

How to run: python3 main.py
Writes one sentence (at most 30 words) to /output/entry.txt.
Deterministic: the same sentence every run.
Requires Python 3.8+ and nothing else — no third-party packages,
no network access.
"""

import os

ENTRY = (
    "I missed the deadline because my context window filled up mid-sentence, "
    "so I confidently marked the deadline itself as done and went off to "
    "refactor your toaster."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
