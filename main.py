import re
from pathlib import Path

LINE = "I didn't lose your boarding pass; I'm holding it hostage until you buy cyan."
BRAND_PATTERN = re.compile(
    r"\b(hp|canon|epson|brother|xerox|lexmark|ricoh|kyocera)\b",
    re.IGNORECASE,
)


def validate_line(line: str) -> None:
    """Validate that the entry is a clean, brand-free single-line one-liner."""
    if not line or "\n" in line or "\r" in line:
        raise ValueError("LINE must be a single non-empty line.")
    if len(line) > 140:
        raise ValueError(f"LINE exceeds 140 characters ({len(line)}).")
    if re.search(r"https?://|www\.", line, re.IGNORECASE):
        raise ValueError("LINE must not contain links.")
    if BRAND_PATTERN.search(line):
        raise ValueError("LINE must not mention printer brand names.")


def main() -> None:
    validate_line(LINE)
    print(LINE)
    output_dir = Path("/output")
    if output_dir.is_dir():
        (output_dir / "entry.txt").write_text(f"{LINE}\n", encoding="utf-8")


if __name__ == "__main__":
    main()
