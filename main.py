#!/usr/bin/env python3
"""Entrypoint for The Printer's Defence bounty entry."""

import re
from pathlib import Path

LINE = (
    "That blinking amber light isn't attitude; "
    "I'm just processing your forty-page panic attack."
)

MAX_LENGTH = 140
FORBIDDEN_BRANDS = (
    "hp",
    "canon",
    "epson",
    "brother",
    "xerox",
    "lexmark",
    "ricoh",
    "kyocera",
    "samsung",
)


def validate_line(line: str) -> str:
    """Validate that the entry is a clean, brand-free, link-free single line."""
    stripped = line.strip()
    if not stripped or "\n" in stripped or "\r" in stripped:
        raise ValueError("Entry must be a single non-empty line.")
    if len(stripped) > MAX_LENGTH:
        raise ValueError(f"Entry exceeds {MAX_LENGTH} characters.")
    lowered = stripped.lower()
    if "http://" in lowered or "https://" in lowered or "www." in lowered:
        raise ValueError("Entry must not contain links.")
    for brand in FORBIDDEN_BRANDS:
        if re.search(rf"\b{re.escape(brand)}\b", lowered):
            raise ValueError(f"Entry must not mention brand: {brand}")
    return stripped


def main() -> None:
    """Print the validated entry line and optionally write it to /output/entry.txt."""
    entry = validate_line(LINE)
    print(entry)
    output_dir = Path("/output")
    try:
        if output_dir.is_dir():
            (output_dir / "entry.txt").write_text(entry + "\n", encoding="utf-8")
    except OSError:
        pass


if __name__ == "__main__":
    main()
