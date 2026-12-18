"""Grandma's Funniest One-Liner entry.

Writes one short text a grandma would send to /output/entry.txt.
The gate requires UTF-8 text of 1 to 120 characters, not only
white space, on a single line.
"""

import os

# Revision notes (second pass):
# The first draft leaned on the well-worn will-versus-prayers gag.
# This line keeps the meddling-grandma voice but moves her somewhere
# fresher -- inside a dating app, supposedly checking her grandchild's
# matches -- and lands on "leftovers", which works twice: the men who
# picked Grandma first, and the Sunday food she is famous for serving.
# "Sweetie" and the kiss emoji give it the warmth and typing habits of
# a real grandma text, and the whole joke reads in one pass.
LINE = (
    "Sweetie, I joined that dating app to vet your matches — "
    "three men picked me, so Sunday you're getting my leftovers 😘"
)

MAX_CHARS = 120


def check(line):
    """Return the line if it passes the gate, else raise.

    Mirrors the sealed scorer (UTF-8, 1-120 characters, not only
    white space) and adds the brief's own shape: exactly one line,
    no padding at either end, no stray control characters.
    """
    if not line.strip():
        raise ValueError("line is only white space")
    if line != line.strip():
        raise ValueError("line has leading or trailing white space")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in line):
        raise ValueError("line contains a control character")
    if len(line) > MAX_CHARS:
        raise ValueError(f"line is {len(line)} characters, over {MAX_CHARS}")
    line.encode("utf-8")
    return line


def main():
    line = check(LINE)
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
        with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(line + "\n")
    except OSError:
        # Local run without a writable /output: write beside this file.
        here = os.path.dirname(os.path.abspath(__file__))
        with open(os.path.join(here, "entry.txt"), "w", encoding="utf-8", newline="\n") as fh:
            fh.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
