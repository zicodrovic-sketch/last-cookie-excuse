"""Last Cookie Excuse entry: writes one funny excuse line."""

import os

LINE = (
    "My brother blamed the dog for the first eleven, "
    "so I ate the last one to make his lie come true."
)


def validate(line: str) -> str:
    """Gate check: UTF-8 text, 1-120 characters, a single line."""
    if not 1 <= len(line) <= 120:
        raise ValueError(f"line must be 1-120 characters, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if not line.strip():
        raise ValueError("line must not be only white space")
    line.encode("utf-8")  # raises if not encodable
    return line


def main() -> None:
    line = validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
