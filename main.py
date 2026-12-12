#!/usr/bin/env python3
"""Write the one-line expired-session notice to /output/entry.txt.

Python 3.13 standard library only. The entry is a single line of at most
199 characters: the 'your session has expired, please log in again'
notice, rewritten to be funny and painful.
"""

import os
from pathlib import Path

LINE = (
    "Your session has expired. It ghosted you mid-sentence and kept "
    "everything you wrote \u2014 please log in again to meet the "
    "stranger who will do it all over again."
)


def main() -> None:
    out_dir = Path(os.environ.get("ENTRY_OUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    text = LINE.strip()
    assert 1 <= len(text) <= 199, f"line is {len(text)} characters"
    assert text == text.strip()
    assert "\n" not in text and "\r" not in text
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
