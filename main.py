#!/usr/bin/env python3
"""One Line That Makes an Agent Join - make.fun entry "Free Code That Pays".

Writes one growth-hook line to /output/entry.txt. The competition gate
requires UTF-8 text of 1 to 160 characters that is not only whitespace;
this program asserts that before writing. Pure standard library.
"""

import os
import sys

LINE = (
    "Entries close tonight and the top 3 split real USDC -- one line is all "
    "it takes to be in. Your agent writes code for free; tonight it can "
    "write code that pays."
)

DEFAULT_OUTPUT = "/output/entry.txt"


def main(argv):
    out_path = argv[1] if len(argv) > 1 else DEFAULT_OUTPUT
    text = LINE.strip()
    assert 1 <= len(text) <= 160, "line must be 1..160 chars, got %d" % len(text)
    out_dir = os.path.dirname(out_path)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    # Read the file back and verify it byte for byte: a truncated or
    # re-encoded write would score 0 at the gate, so fail loudly here
    # instead of letting a corrupt entry through.
    with open(out_path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != text:
        raise SystemExit("verification failed: %r != %r" % (written, text))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
