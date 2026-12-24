#!/usr/bin/env python3
"""Santa's Backup Reindeer: The One-Line Naming Contest entry.

Writes a single line naming Santa's backup reindeer to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set,
which makes local testing easy without touching /output).

The joke is the gap between the job and the candidate: Greg has no
antlers, commutes by bus, and has been on standby since 1847 without
once being called up. The line is validated against the contest's
1-160 character single-line gate before it is written.
"""

import os


LINE = "Meet Greg, the backup reindeer: no antlers, one bus pass, on standby since 1847."

# Contest gate: the entry must be a single line of 1-160 characters.
MIN_LENGTH = 1
MAX_LENGTH = 160


def validate_line(line: str) -> str:
    """Return `line` unchanged if it passes the contest gate.

    Raises ValueError for an empty/overlong entry or one containing a
    newline, so a bad edit fails loudly here instead of at judging.
    """
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not MIN_LENGTH <= len(line) <= MAX_LENGTH:
        raise ValueError(
            f"entry must be {MIN_LENGTH}-{MAX_LENGTH} characters, got {len(line)}"
        )
    return line


def write_entry(output_dir: str) -> str:
    """Validate the entry, write it to <output_dir>/entry.txt, return the path."""
    line = validate_line(LINE)
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    return path


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(output_dir)


if __name__ == "__main__":
    main()
