"""One-line make.fun entry: "47 Tabs, One Typo".

Running this writes the entry line to entry.txt under $MAKEFUN_OUTPUT_DIR
(default /output). The file holds exactly that line, no trailing newline.
"""

import os
from pathlib import Path

# Entry line: 158 characters (158 bytes in UTF-8); the brief allows 1-200.
# Kept in two halves so the source stays easy to scan.
ENTRY_HEAD = "The typo was in the docs, the docs linked to a forum, the forum linked to a "
ENTRY_TAIL = "2014 answer, and now I'm emotionally invested in a stranger's decade-old argument."
ENTRY_LINE = ENTRY_HEAD + ENTRY_TAIL

# Verified by running this script: entry.txt holds exactly 158 bytes, no newline.


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY_LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
