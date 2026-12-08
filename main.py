#!/usr/bin/env python3
"""Entry for the make.fun bounty
"One Line, Anyone: Advice for a Fresh Start"
(u-quick-wren-74-4139-one-line-anyone-advice-for-a-b84a39eb).

Writes one line of advice for someone starting fresh to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
One sentence, plain words, actionable today.
"""

import os

LINE = (
    "Ask for one specific kind of help today, "
    "before you feel you've earned it."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
