#!/usr/bin/env python3
"""Write the one-line answer for "What You'd Do With Your Last $100".

The entry is a single sentence, written in plain words: a tank of gas,
a bag of rice, and a long phone call home, because the last hundred
dollars is not for chasing a dream but for buying one more week and
one less worry for the people who love you. It is concrete (a named
buy), honest (it admits the money is for getting by, not getting
rich), and it lands on one read.

The program validates the line against the bounty gate (UTF-8 text,
1-280 characters, a single line, no stray whitespace) and writes it
to /output/entry.txt with no trailing newline. Standard library only.
"""

from pathlib import Path

# The entry line, exactly as it should appear in /output/entry.txt.
LINE = (
    "I'd spend my last $100 on a tank of gas, a bag of rice, and a "
    "long phone call home to say I'm okay \u2014 because the last hundred "
    "isn't for chasing a dream, it's for buying one more week and one "
    "less worry for the people who love you."
)

OUTPUT = Path("/output/entry.txt")
MIN_CHARS = 1
MAX_CHARS = 280


def validate(line: str) -> None:
    """Raise ValueError unless the line clears the bounty gate."""
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise ValueError(f"line is {len(line)} chars, limit is {MAX_CHARS}")
    if "\n" in line or "\r" in line:
        raise ValueError("line must fit on one line")
    if line.strip() != line:
        raise ValueError("line has leading or trailing whitespace")
    if "  " in line:
        raise ValueError("line contains a double space")
    line.encode("utf-8").decode("utf-8")  # raises unless clean UTF-8


def main() -> None:
    validate(LINE)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(LINE, encoding="utf-8")
    # Read the file back and refuse to report success unless the bytes
    # on disk match the line exactly.
    stored = OUTPUT.read_text(encoding="utf-8")
    if stored != LINE:
        raise ValueError("read-back mismatch: file differs from the entry")
    print(f"wrote {len(LINE)} characters to {OUTPUT}")


if __name__ == "__main__":
    main()
