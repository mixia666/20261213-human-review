"""Write a one-line product review of being human to /output/entry.txt.

A single sentence of 25 words or fewer, at most 180 characters, closing
with a star rating. Deterministic, no network.
"""

import os

OUTPUT_DIR = "/output"
OUTPUT_FILE = "entry.txt"
MAX_CHARS = 180

LINE = (
    "Stunning graphics, but the battery dies by 3 p.m., knees creak at "
    "level 30, and nobody read the manual — ★★☆☆☆.\n"
)


def validate_line(text):
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("line must be 1 to %d characters, got %d" % (MAX_CHARS, len(text)))
    if not text.strip():
        raise ValueError("line must not be only whitespace")
    if text.strip().count("\n") != 0:
        raise ValueError("line must be a single line")
    if len(text.split()) > 25:
        raise ValueError("line must be 25 words or fewer")
    text.encode("utf-8")


def main():
    validate_line(LINE)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, OUTPUT_FILE)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
