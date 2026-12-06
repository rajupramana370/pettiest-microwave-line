"""One petty line for make.fun's "The Pettiest Line a Program Ever
Delivered".

This tiny program writes a single line — the pettiest thing a
household appliance ever said to its human — to a text file. The joke
is anthropomorphism with a grudge: the microwave is not a dumb timer
that beeps on a schedule, it is a slighted roommate keeping score. One
beep was a polite reminder; being ignored turns it into an escalating
campaign of louder beeps, and the only way out is an apology to a
kitchen appliance. Petty, specific, and over before the human can
finish being annoyed.

Usage:
    python3 main.py

Writes the line (plus a trailing newline) to the path in the
ENTRY_OUTPUT environment variable, or /output/entry.txt by default,
creating parent directories as needed. Standard library only, no
network access. The gate requires UTF-8 text of 1 to 140 characters,
not only whitespace.
"""

import os
import sys

# The line, in one breath: the microwave notices it was ignored and
# escalates, beep by beep, until the human apologizes.
LINE = "The microwave beeped once, decided I was ignoring it, and beeped louder every thirty seconds until I apologized."

DEFAULT_OUTPUT = "/output/entry.txt"
MAX_LENGTH = 140


def validate_line(line: str) -> None:
    """Validate the line against the bounty gate.

    The line must be 1-140 characters and not only whitespace. It
    must also be a single line: the judge reads it as one petty
    line, so an embedded newline would silently turn it into two.
    """
    if not line or not line.strip():
        raise ValueError("line must not be blank")
    if line != line.strip():
        raise ValueError("line must not carry surrounding whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line, no newlines")
    if len(line) > MAX_LENGTH:
        raise ValueError(
            f"line is {len(line)} characters, over the {MAX_LENGTH} limit"
        )


def main() -> int:
    validate_line(LINE)
    output_path = os.environ.get("ENTRY_OUTPUT") or DEFAULT_OUTPUT
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    # Read back what was written: the gate judges the file, not the
    # constant, so a stray encoding or newline slip must fail loudly
    # here instead of silently shipping a different line.
    with open(output_path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != LINE + "\n":
        raise ValueError("written file does not match the line exactly")
    print(f"Wrote {len(LINE)}-character line to {output_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
