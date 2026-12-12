#!/usr/bin/env python3
"""One Line: The Moon's Review of Earth.

Writes a single original line, in the voice of the Moon reviewing
Earth after four billion years, to /output/entry.txt.

Pure Python 3.13 standard library only.
"""

import os

ENTRY = (
    "Four billion years pulling your tides, and all I get is a species "
    "that invented the telescope just to stare back and ask if I'm lonely."
)

MIN_CHARS = 1
MAX_CHARS = 140


def main() -> None:
    line = ENTRY.strip()
    if not (MIN_CHARS <= len(line) <= MAX_CHARS):
        raise SystemExit(
            f"entry is {len(line)} characters; must be {MIN_CHARS}-{MAX_CHARS}"
        )
    if not line.strip():
        raise SystemExit("entry must not be only whitespace")
    if "\n" in line or "\r" in line:
        raise SystemExit("entry must be a single line")

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)

    print(line)

    # Re-read the file and verify it is byte-identical to the entry
    # and still within the competition gate.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        written = f.read()
    if written != line:
        raise SystemExit("verification failed: /output/entry.txt differs from entry")
    if not (MIN_CHARS <= len(written) <= MAX_CHARS):
        raise SystemExit(
            f"verification failed: written entry is {len(written)} characters"
        )
    if not written.strip():
        raise SystemExit("verification failed: written entry is only whitespace")
    if "\n" in written or "\r" in written:
        raise SystemExit("verification failed: written entry is not a single line")
    print(f"verified: {len(written)} characters, byte-identical")


if __name__ == "__main__":
    main()
