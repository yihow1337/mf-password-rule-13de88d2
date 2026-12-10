#!/usr/bin/env python3
"""Write the password rule to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).

One line, UTF-8, byte-identical on every run.
"""

import os
import pathlib

RULE = (
    "Password must contain at least one character from the list of "
    "prohibited characters. The list is unavailable."
)


def main() -> None:
    out_dir = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(RULE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
