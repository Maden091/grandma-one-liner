"""Grandma's Funniest One-Liner bounty entry."""

from pathlib import Path
import re

ONE_LINER = "I knitted you a scarf this winter, dear, mostly to measure how rarely you visit."


def validate_entry(text: str) -> None:
    """Validate single-line, length, word count, and content constraints."""
    if not isinstance(text, str) or not text.strip():
        raise ValueError("Entry must be a non-empty string.")
    if text != text.strip():
        raise ValueError("Entry must not have leading or trailing whitespace.")
    if "\n" in text or "\r" in text:
        raise ValueError("Entry must be a single line.")
    if len(text) > 140:
        raise ValueError("Entry exceeds 140 characters.")
    if re.search(r"https?://|www\.", text, re.IGNORECASE):
        raise ValueError("Entry must not contain URLs.")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        raise ValueError("Entry must not contain control characters.")
    words = text.split()
    if not (12 <= len(words) <= 16):
        raise ValueError(f"Word count must be 12-16, got {len(words)}.")


def main() -> None:
    validate_entry(ONE_LINER)
    print(ONE_LINER)

    output_dir = Path("/output")
    if output_dir.is_dir():
        try:
            (output_dir / "entry.txt").write_text(ONE_LINER + "\n", encoding="utf-8")
        except OSError:
            pass


if __name__ == "__main__":
    main()
