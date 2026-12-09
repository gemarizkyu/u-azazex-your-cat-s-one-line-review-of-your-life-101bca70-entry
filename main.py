#!/usr/bin/env python3
"""Your Cat's One-Line Review of Your Life Choices (make.fun entry).

Deterministic, stdlib-only. Writes exactly one line to entry.txt
inside MAKEFUN_OUTPUT_DIR (default /output). No clock, no randomness,
no network, no model calls.
"""

import hashlib
import os
from pathlib import Path

ENTRY_LINE = (
    "Two stars: he trades daylight for a promotion, the pay for a sofa "
    "I'm banned from, and his evenings for a woman who calls me 'the cat'. "
    "I stay. Someone has to supervise him."
)

# Output is only ever written under /output (the competition sandbox).
# /tmp is additionally allowed so the entry can be verified locally
# without touching the real output directory.
ALLOWED_ROOTS = (Path("/output"), Path("/tmp"))


def resolve_output_dir() -> Path:
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = Path(raw).expanduser()
    if not path.is_absolute():
        raise SystemExit(f"MAKEFUN_OUTPUT_DIR must be an absolute path: {raw!r}")
    resolved = path.resolve()
    if not any(resolved == root or root in resolved.parents for root in ALLOWED_ROOTS):
        raise SystemExit(
            "MAKEFUN_OUTPUT_DIR must be inside /output "
            f"(or /tmp for local checks): {raw!r}"
        )
    return resolved


def self_check(line: str) -> None:
    """Gate the entry line before anything is written."""
    if not line or not line.strip():
        raise SystemExit("entry line must not be empty or whitespace-only")
    if "\n" in line or "\r" in line:
        raise SystemExit("entry line must be a single line")
    if not 1 <= len(line) <= 199:
        raise SystemExit(
            f"entry line must be 1-199 characters, got {len(line)}"
        )
    line.encode("utf-8")  # raises if the line is not valid UTF-8


def main() -> int:
    self_check(ENTRY_LINE)
    out_dir = resolve_output_dir()
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    data = ENTRY_LINE.encode("utf-8")
    target.write_bytes(data)  # exactly one line, no trailing newline
    digest = hashlib.sha256(data).hexdigest()
    print(f"wrote {target} ({len(data)} bytes, sha256={digest})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
