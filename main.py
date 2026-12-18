#!/usr/bin/env python3
"""Write one fridge-at-midnight line for the program/v1 harness."""

from pathlib import Path

LINE = (
    "I open the fridge at midnight and the leftover rice sighs, "
    "'Sir, this is your fourth visit tonight and the menu has not changed.'"
)


def check_line() -> None:
    """Keep the entry inside the one-to-280-character gate."""
    if not 1 <= len(LINE) <= 280:
        raise ValueError("line is outside the character gate")
    if "\n" in LINE or not LINE.strip():
        raise ValueError("line must be one non-empty line")


def write_line() -> Path:
    """Write the line to the harness output, with a local fallback."""
    check_line()
    candidates = [Path("/output/entry.txt"), Path.cwd() / "output" / "entry.txt"]
    last_error = None
    for target in candidates:
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(LINE + "\n", encoding="utf-8")
            return target
        except OSError as error:
            last_error = error
    raise last_error


if __name__ == "__main__":
    write_line()
