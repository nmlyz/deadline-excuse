#!/usr/bin/env python3
"""Write one deadline excuse line.

Writes a single fixed line to /output/entry.txt (or to
$MAKEFUN_OUTPUT_DIR/entry.txt when that variable is set).
Deterministic: the same single line is written on every run.
"""

import os
import stat
import sys

LINE = (
    "I wrote a test for the deadline; the test passed, "
    "the deadline failed, and I shipped the test."
)

# The entry gate: 1-200 characters, not blank, at most 30 words, one sentence.
MAX_CHARS = 200
MAX_WORDS = 30

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    if not (1 <= len(LINE) <= MAX_CHARS) or not LINE.strip():
        sys.exit("entry line fails the length gate")
    if len(LINE.split()) > MAX_WORDS:
        sys.exit("entry line exceeds the word limit")
    if LINE.count(".") != 1:
        sys.exit("entry line is not one sentence")
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    # Verify the write: read the file back and confirm it is exactly LINE.
    with open(path, "rb") as f:
        written = f.read()
    if written != LINE.encode("utf-8"):
        sys.exit("entry.txt does not match the entry line after write")
    # The grader collects outputs as another user: leave the file readable.
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
