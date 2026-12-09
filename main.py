"""Build the phone's funniest one-liner and write it to the entry file.

The joke is assembled from three named clauses so each beat of the
setup and the punchline stays readable on its own.
"""

import os
from pathlib import Path

# Gate limits from the kit: the entry must be 1 to 200 characters.
MIN_ENTRY_CHARS = 1
MAX_ENTRY_CHARS = 200


def _clauses() -> list[str]:
    """Return the joke's clauses in spoken order."""
    setup = "You snoozed me nine times this morning,"
    blame = "then blamed me for being late,"
    punchline = "and I have never felt more like your coworker."
    return [setup, blame, punchline]


def build_line() -> str:
    """Join the clauses into the single entry line."""
    return " ".join(_clauses())


def validate_line(line: str) -> str:
    """Reject a line the gate would refuse, else return it unchanged."""
    if len(line) < MIN_ENTRY_CHARS or not line.strip():
        raise ValueError("entry line must not be blank")
    if len(line) > MAX_ENTRY_CHARS:
        raise ValueError(
            f"entry line is {len(line)} chars, over the {MAX_ENTRY_CHARS} cap"
        )
    return line


def entry_path() -> Path:
    """Resolve the output file, honouring the harness override."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(output_dir) / "entry.txt"


def main() -> None:
    line = validate_line(build_line())
    path = entry_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
