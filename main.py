#!/usr/bin/env python3
"""Santa's Backup Reindeer: The One-Line Naming Contest entry.

Writes a single line naming Santa's backup reindeer to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set,
which makes local testing easy without touching /output).
"""

import os


LINE = "Meet Greg, the backup reindeer: no antlers, one bus pass, on standby since 1847."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
