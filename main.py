#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Codebase — make.fun entry.

Writes one roast line to /output/entry.txt. The target is real: the
round-2 workspace itself, ~/workspace/makefun/round2, which at 2am held
100 main.py files doing the same thing, 103 copies of kit.tgz, and
1.1 GB of identical tarballs. Stdlib only.
"""

import os

LINE = (
    "I opened round2 at 2am and found 100 main.py files doing the same "
    "thing, 103 kit.tgz copies and 1.1 GB of tarballs, a folder so "
    "repetitive even copy-paste filed a complaint."
)


def main() -> None:
    # Gate: entry must be 1-180 UTF-8 characters, not only whitespace.
    # This line is 173 characters, one sentence, no trailing newline.
    if not (1 <= len(LINE) <= 180) or not LINE.strip():
        raise ValueError("entry line fails the 1-180 char gate")
    os.makedirs("/output", exist_ok=True)
    tmp_path = "/output/.entry.txt.tmp"
    final_path = "/output/entry.txt"
    with open(tmp_path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    os.replace(tmp_path, final_path)
    os.chmod(final_path, 0o644)


if __name__ == "__main__":
    main()
