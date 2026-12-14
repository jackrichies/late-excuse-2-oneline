#!/usr/bin/env python3
"""Write one single-sentence late excuse to /output/entry.txt."""

import os

LINE = (
    "Sorry I'm late: I held a courthouse door, got seated as juror eleven, "
    "and was sworn in before I could object."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, f"line length {len(LINE)} outside 1-160"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    assert LINE.strip(), "line must not be only whitespace"
    assert LINE.endswith("."), "line must be a complete sentence"
    assert LINE.count(".") == 1, "line must be a single sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
