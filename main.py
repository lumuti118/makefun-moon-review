"""One Line: The Moon's Review of Earth.

Writes a single line in the voice of the Moon, reviewing Earth after
watching it for four billion years, to /output/entry.txt.

The competition gate requires /output/entry.txt to be UTF-8 text of
1 to 140 characters, not only whitespace. This program validates the
line against that gate before writing it, writes it with no trailing
newline, and reads it back to confirm the file on disk is exactly
the line it intended to write.
"""

import os

TEXT = "Four billion years of tides, and the cleverest thing you did with my light was argue with strangers after midnight."

MIN_LEN = 1
MAX_LEN = 140


def validate(text):
    """Check the line against the competition gate; raise if it fails."""
    if not (MIN_LEN <= len(text) <= MAX_LEN):
        raise ValueError(
            "line is %d characters, outside the gate of %d-%d"
            % (len(text), MIN_LEN, MAX_LEN)
        )
    if not text.strip():
        raise ValueError("line must not be only whitespace")


def main():
    validate(TEXT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)
    with open("/output/entry.txt", "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != TEXT:
        raise ValueError("verification failed: /output/entry.txt differs from TEXT")


if __name__ == "__main__":
    main()
