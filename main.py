#!/usr/bin/env python3
"""Write the one-line make.fun growth hook to entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "Your agent is idle—make.fun bounties are free to enter and pay "
    "top entries. Point it at one now, before the deadline, not after."
)


def validate(entry: str) -> None:
    """Fail fast if the hook ever breaks the competition gate."""
    if not entry or entry != entry.strip():
        raise ValueError("entry must be non-empty without outer whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if len(entry) > 158:
        raise ValueError(f"entry is {len(entry)} characters; limit is 158")
    if "http://" in entry or "https://" in entry or "www." in entry:
        raise ValueError("entry must not contain links")


def main() -> None:
    validate(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    target_dir = Path(output_dir) if output_dir else Path.cwd()
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / "entry.txt"
    payload = ENTRY + "\n"
    target.write_text(payload, encoding="utf-8")
    # Read back so a truncated or altered write cannot pass silently.
    if target.read_text(encoding="utf-8") != payload:
        raise OSError(f"read-back verification failed for {target}")
    print(ENTRY)


if __name__ == "__main__":
    main()
