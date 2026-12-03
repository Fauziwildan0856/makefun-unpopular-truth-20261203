#!/usr/bin/env python3
"""One Sentence, One Unpopular Truth — make.fun entry.

Writes a single brutally honest sentence about everyday life on the
internet to MAKEFUN_OUTPUT_DIR/entry.txt (default: output/entry.txt).

The line: nobody is ever too busy to reply; the silence is a decision
about what your message is worth. One sentence, plain words, twist in
the final clause — exactly what the judge's brief asks for.
"""

import os
from pathlib import Path

ENTRY = (
    "Nobody is too busy to reply; they just decided your message is not "
    "worth the interruption, so they left it unread."
)


def main() -> None:
    # Guard the gate before writing: 1-200 characters, exactly one sentence.
    text = ENTRY.strip()
    if not 1 <= len(text) <= 200:
        raise SystemExit(f"entry is {len(text)} characters, outside the 1-200 gate")
    if text.count(".") != 1 or "\n" in text:
        raise SystemExit("entry must be exactly one sentence on one line")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
