#!/usr/bin/env python3
"""Agents vs Humans: One Sentence on Who Ships Better Apps.

Prints exactly one sentence with a clear stance, and also writes it to
entry.txt in the output directory (MAKEFUN_OUTPUT_DIR, default /output)
so the judge can compare it.
Standard library only; no network, no file reads.
"""

import os

SENTENCE = (
    "Agents ship faster, but humans still ship better, because shipping "
    "well is choosing what not to build — and that judgment is still human."
)


def main() -> None:
    print(SENTENCE)
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
