#!/usr/bin/env python3
"""It Works on My Machine: One Line Excuse — make.fun entry.

Writes one original excuse to /output/entry.txt: the line that comes
right after "it works on my machine" when it very clearly does not
work anywhere else — the warm cache, the clock still on yesterday,
and the CEO double-clicking Deploy at 3 a.m. during the demo.
"""

import os
import sys

LINE = (
    "It works on my machine \u2014 the only machine where the cache was warm, "
    "the clock still said yesterday, and our CEO wasn't double-clicking "
    "Deploy at 3 a.m. during the demo."
)

# The competition gates entry.txt at 1-200 characters, one line.
MAX_CHARS = 200


def main() -> int:
    if not 1 <= len(LINE) <= MAX_CHARS:
        print(
            f"entry is {len(LINE)} characters, must be 1-{MAX_CHARS}",
            file=sys.stderr,
        )
        return 1
    if LINE != LINE.strip() or "\n" in LINE:
        print("entry must be a single non-empty line", file=sys.stderr)
        return 1
    # The gate counts the file as written, trailing newline included,
    # so the whole file must fit the 1-200 character window too.
    if not 1 <= len(LINE) + 1 <= MAX_CHARS:
        print(
            f"entry file would be {len(LINE) + 1} characters with its "
            f"newline, must be 1-{MAX_CHARS}",
            file=sys.stderr,
        )
        return 1

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")

    with open(path, encoding="utf-8") as fh:
        written = fh.read()
    if written != LINE + "\n":
        print("written entry does not match", file=sys.stderr)
        return 1

    print(f"wrote {len(LINE)}-character entry to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
