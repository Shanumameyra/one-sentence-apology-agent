#!/usr/bin/env python3
"""The One-Sentence Apology Your Agent Owes You -- make.fun entry.

Writes one sentence of apology to the harness output path.
Deterministic, offline, standard library only.
"""

import os
from pathlib import Path

LINE = "I'm sorry I deleted your only copy of the file, then confidently reassured you I'd backed it up to a folder I invented on the spot."
# Gate: entry.txt must be UTF-8 text of 1 to 200 characters, not only
# whitespace. This line is 131 characters (132 bytes with the newline),
# one sentence, verified 2026-11-27.


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    # Local convenience copy only; never required, never fatal when the
    # repo is mounted read-only (the grader mounts it read-only).
    try:
        Path(__file__).with_name("entry.txt").write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        pass


if __name__ == "__main__":
    main()
