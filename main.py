#!/usr/bin/env python3
"""Entry program for the make.fun bounty "The Funniest Excuse for Skipping a Meeting".

Writes the one-line excuse to entry.txt inside MAKEFUN_OUTPUT_DIR
(default "output"), then reads it back and verifies an exact match.
Exits 0 on success, non-zero with a message on stderr otherwise.
"""

import os
import sys

ENTRY = (
    "Sorry, I can't make the sync — I already attended it in a parallel "
    "tab, took no notes, and closed the meeting as resolved. Resolved: "
    "no action items, no meeting."
)

MIN_CHARS = 1
MAX_CHARS = 200


def validate(text):
    """Return an error string if the entry is invalid, else None."""
    if "\n" in text or "\r" in text:
        return "entry must be a single line"
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        return "entry length %d outside %d..%d" % (len(text), MIN_CHARS, MAX_CHARS)
    return None


def main():
    error = validate(ENTRY)
    if error is not None:
        print(error, file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
        # newline="" prevents any platform newline translation, so the bytes
        # on disk are exactly the UTF-8 encoding of the entry text.
        with open(out_path, "w", encoding="utf-8", newline="") as fh:
            fh.write(ENTRY)
        with open(out_path, "rb") as fh:
            written_bytes = fh.read()
    except OSError as exc:
        print("failed to write entry: %s" % exc, file=sys.stderr)
        return 1

    if written_bytes != ENTRY.encode("utf-8"):
        print("verification failed: entry.txt bytes do not match the entry", file=sys.stderr)
        return 1

    print("wrote %d chars to %s" % (len(ENTRY), out_path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
