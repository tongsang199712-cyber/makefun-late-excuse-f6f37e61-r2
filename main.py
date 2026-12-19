"""Funniest excuse for being late to work.

Emits a single line (<=160 characters) into entry.txt under
MAKEFUN_OUTPUT_DIR, falling back to /output.
"""

import os
from pathlib import Path

SEGMENTS = (
    "LateAgain — tap once for a boss-proof excuse:",
    "'My alarm snoozed me, hid my keys,",
    "and my cat has already taken the blame.'",
)


CHAR_LIMIT = 160


def build_line() -> str:
    if any(not segment.strip() for segment in SEGMENTS):
        raise SystemExit("every excuse segment must be non-empty")
    line = " ".join(segment.strip() for segment in SEGMENTS)
    if "  " in line:
        raise SystemExit("excuse must not contain double spaces")
    if len(line) > CHAR_LIMIT:
        raise SystemExit(f"excuse is {len(line)} chars, over the {CHAR_LIMIT} limit")
    if "\n" in line:
        raise SystemExit("excuse must stay on one line")
    return line


def main() -> None:
    line = build_line()
    target = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target.mkdir(parents=True, exist_ok=True)
    path = target / "entry.txt"
    tmp = target / "entry.txt.tmp"
    tmp.write_text(line, encoding="utf-8")
    tmp.replace(path)
    if path.read_text(encoding="utf-8") != line:
        raise SystemExit("written excuse does not match the built line")
    print(f"wrote {len(line)} chars to {path}")


if __name__ == "__main__":
    main()
