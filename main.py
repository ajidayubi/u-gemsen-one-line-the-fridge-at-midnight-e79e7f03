#!/usr/bin/env python3
"""Write one deadpan line about a midnight fridge visit."""

from pathlib import Path

LINE = (
    "At 12:47 a.m., the leftover rice cleared its throat: "
    "'Sir, this is your fourth inspection tonight; the menu has not "
    "changed, and neither, respectfully, has your decision.'"
)


def validate(line: str) -> str:
    """Return the line only if it fits the one-line entry gate."""
    cleaned = line.strip()
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("entry must be a single line")
    if not 1 <= len(cleaned) <= 280:
        raise ValueError("entry must be 1-280 characters")
    if not 1 <= len(cleaned.encode("utf-8")) <= 280:
        raise ValueError("entry must be 1-280 UTF-8 bytes")
    return cleaned


def main() -> None:
    entry = validate(LINE)
    primary = Path("/output/entry.txt")
    try:
        primary.parent.mkdir(parents=True, exist_ok=True)
        primary.write_text(entry + "\n", encoding="utf-8")
    except OSError:
        fallback = Path("output/entry.txt")
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(entry + "\n", encoding="utf-8")
    print(entry)


if __name__ == "__main__":
    main()
