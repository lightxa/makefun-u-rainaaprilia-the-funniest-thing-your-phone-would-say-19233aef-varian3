#!/usr/bin/env python3
"""u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef entry,
variant 3.

Writes the funniest line a phone could say if it could talk to
/output/entry.txt. Python 3.13, standard library only, deterministic,
no network at runtime. Outside the grader's container the
MAKEFUN_OUTPUT_DIR environment variable stands in for /output:

    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py

The gate reads the file as UTF-8 text of 1 to 200 characters with at
least one non-whitespace character, and the judge reads exactly the
bytes written, so the line is written with no trailing line end.

The joke: the phone rang faithfully through nine snoozes, and the
owner still blamed it for being late. The punch lands in the last
words, where the phone stops sounding like a gadget and starts
sounding like an underappreciated coworker.
"""

import os
from pathlib import Path

OUTPUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))

SETUP = "You snoozed me nine times this morning, then blamed me for being late,"
PUNCHLINE = "and I have never felt more like your coworker."

LINE = f"{SETUP} {PUNCHLINE}"


def validate_gate(text: str) -> str:
    """Check the entry against the competition gate.

    The gate requires UTF-8 text between 1 and 200 characters that is
    not whitespace only. Raises ValueError on any violation so a bad
    entry can never reach the output file silently.
    """
    decoded = text.encode("utf-8").decode("utf-8")
    if not 1 <= len(decoded) <= 200:
        raise ValueError("entry must be 1 to 200 characters")
    if not decoded.strip():
        raise ValueError("entry must not be whitespace only")
    return decoded


def main() -> None:
    text = validate_gate(LINE)
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    (OUTPUT_DIR / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
