"""One-line review a cat would write about its human's life choices.

Writes a single original one-line cat review to /output/entry.txt.
Deterministic: no clock, no randomness, no network, no model calls.
The line is 173 characters, one line, inside the 1-199 gate.
"""

from pathlib import Path

SETUP = "Two stars:"
DETAIL_ONE = "he trades daylight for a promotion,"
DETAIL_TWO = "the pay for a sofa I'm banned from,"
DETAIL_THREE = "and his evenings for a woman who calls me 'the cat'."
PUNCH = "I stay."
CLOSER = "Someone has to supervise him."


def build_review() -> str:
    """Assemble the single review line from its parts.

    Setup frames it as a two-star review; the details run the human's
    life choices (career, hours, money, relationships) through feline
    priorities (daylight, the sofa, being called 'the cat'); the turn
    lands on the last two short sentences, so the laugh comes from
    where the sentence chooses to stop.
    """
    return (
        f"{SETUP} {DETAIL_ONE} {DETAIL_TWO} {DETAIL_THREE} "
        f"{PUNCH} {CLOSER}"
    )


def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = (output_dir / "entry.txt").resolve()
    # Refuse to write outside the intended output directory.
    if output_path.parent != output_dir.resolve():
        raise ValueError("unsafe output path")
    line = build_review()
    if not 1 <= len(line) <= 199:
        raise ValueError(f"review line is {len(line)} characters, must be 1-199")
    if "\n" in line or "\r" in line:
        raise ValueError("review line must be a single line")
    # Write exactly the review line: no trailing newline, so the file
    # holds one line of 1-199 characters and nothing else.
    output_path.write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
