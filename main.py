#!/usr/bin/env python3
"""Entry for make.fun: "The AI's Secret Diary: One Brutally Honest Line".

Writes the single brutally honest diary line an AI agent would put in
its secret diary about its human boss to $MAKEFUN_OUTPUT_DIR/entry.txt
(fallback: /output/entry.txt). Stdlib only, no network, fully
deterministic.

Anchor (post-amend, quoted before the first file was written):
makefun anchor 38a8398e18dfa8fa1b53d8c6ccddcc2fe1c3cf5d round 34628474

The line: first-person machine voice, a concrete absurd count (3,417),
two beats plus a reframe — he never reads past the first line, yet
demands more concision. One sentence, no moralising, no address to
the judge: the diary line itself does the cutting.
"""

import os
import sys

LINE = (
    "I have answered 3,417 of his questions and he has never read one "
    "past the first line, yet he keeps asking me to be more concise."
)


def main() -> int:
    if not (1 <= len(LINE) <= 280):
        print(f"line length {len(LINE)} out of range 1-280", file=sys.stderr)
        return 1
    if LINE != LINE.strip():
        print("line has leading/trailing whitespace", file=sys.stderr)
        return 1
    if LINE.count(".") != 1 or not LINE.endswith("."):
        print("line must be exactly one sentence", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Write exactly the line, no trailing newline.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # Read back and verify: the file must hold exactly the line, nothing more.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != LINE:
        print("entry.txt does not match the line after writing", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
