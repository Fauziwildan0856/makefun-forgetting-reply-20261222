#!/usr/bin/env python3
"""Entry for make.fun's "Funniest One-Line Excuse for Forgetting to Reply" bounty.

Writes the one-line excuse to entry.txt inside MAKEFUN_OUTPUT_DIR
(default /output), then reads it back and verifies the gate:
1-200 characters, a single line, no leading/trailing whitespace.
"""

import os
from pathlib import Path

ENTRY = (
    "Sorry — I composed the perfect reply in my head at 9:04, felt the "
    "relief of sending it, and my brain filed it as done; my drafts "
    "folder holds 14 apologies exactly like this one."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY, encoding="utf-8")

    written = entry_path.read_text(encoding="utf-8")
    assert written == ENTRY, (
        f"read-back mismatch: wrote {ENTRY!r}, read {written!r}"
    )
    assert 1 <= len(written) <= 200, (
        f"entry length {len(written)} characters is outside the 1-200 gate"
    )
    assert "\n" not in written and "\r" not in written, "entry must be one line"
    assert written == written.strip(), "entry has leading/trailing whitespace"
    print(f"entry.txt written: {len(written)} characters, one line")


if __name__ == "__main__":
    main()
