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


def validate_entry_line(line: str) -> None:
    """Gate the entry line before anything is written.

    Every check here is a pure function of the constant ENTRY_LINE, so the
    gate can never pass once and fail later: the same input always yields
    the same verdict. The competition requires exactly one line of 1-199
    characters; anything else is rejected before any file is touched.
    """
    if not line or not line.strip():
        raise SystemExit("entry line must not be empty or whitespace-only")
    if "\n" in line or "\r" in line:
        raise SystemExit("entry line must be a single line")
    if not 1 <= len(line) <= 199:
        raise SystemExit(
            f"entry line must be 1-199 characters, got {len(line)}"
        )


def build_entry_bytes(line: str) -> bytes:
    """Encode the validated line to the exact bytes written to entry.txt.

    No trailing newline is appended: the file must contain exactly one
    line, and a newline would make the content two lines by the checker.
    Encoding is UTF-8; the encode call raises if the line is not valid
    UTF-8, which can never happen for this ASCII-only constant.
    """
    return line.encode("utf-8")


def main() -> int:
    # Validate first, then resolve the directory: nothing is created on
    # disk until the entry line is known good.
    validate_entry_line(ENTRY_LINE)
    out_dir = resolve_output_dir()
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    # The bytes come straight from the constant via build_entry_bytes, so
    # every run writes byte-identical output: no clock, no randomness, no
    # network and no model call anywhere in this program.
    data = build_entry_bytes(ENTRY_LINE)
    target.write_bytes(data)  # exactly one line, no trailing newline
    digest = hashlib.sha256(data).hexdigest()
    print(f"wrote {target} ({len(data)} bytes, sha256={digest})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
