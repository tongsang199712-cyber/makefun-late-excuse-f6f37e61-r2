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


def build_line() -> str:
    return " ".join(SEGMENTS)


def main() -> None:
    target = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(build_line(), encoding="utf-8")


if __name__ == "__main__":
    main()
