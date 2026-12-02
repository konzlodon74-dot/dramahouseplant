#!/usr/bin/env python3
"""Drama Queen Houseplant: one dramatic line from an unwatered plant."""
import os

LINE = "Day 19 without water: you watered the plastic plant again, so I will die real, parched, and with perfect posture out of spite."


def validate(text):
    assert isinstance(text, str), "LINE must be a string"
    assert 1 <= len(text) <= 140, f"length {len(text)} out of range 1-140"
    assert text.strip(), "LINE must not be only whitespace"
    assert "\n" not in text and "\r" not in text, "LINE must be a single line"
    for ch in text:
        assert ord(ch) >= 32 and ord(ch) != 127, "control characters not allowed"
    text.encode("utf-8")  # raises if not encodable as UTF-8


def main():
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    print(f"Wrote {len(LINE)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
