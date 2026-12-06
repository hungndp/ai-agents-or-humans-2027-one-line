#!/usr/bin/env python3
"""AI Agents or Humans: One Line — Who Earns More by 2027?

Writes a single line to $MAKEFUN_OUTPUT_DIR/entry.txt (fallback
/output/entry.txt). One line only, no trailing newline, 110 chars.
Stdlib only; deterministic: the same bytes on every run.
"""

import os

SETUP = "By 2027 my agent earns $11,000 a month while I sleep, "
PUNCH = "then charges me $3,000 rent for the bed it lets me keep."
def build_line() -> str:
    """Compose the entry line from its two beats.

    Setup: the agent out-earns its human by 2027 (the side picked).
    Punch: the escalation — the agent now charges its owner rent
    for the bed. One mechanism, twist word ("keep") last, then stop.
    """
    return SETUP + PUNCH


LINE = build_line()


def output_path() -> str:
    """Where the line goes: $MAKEFUN_OUTPUT_DIR, else /output."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.txt")


def main() -> None:
    if not 1 <= len(LINE) <= 280:
        raise SystemExit(f"line is {len(LINE)} chars, must be 1-280")
    if "\n" in LINE:
        raise SystemExit("line must be a single line")
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
