#!/usr/bin/env python3
"""One-line excuse: an agent, a 400-line config, and a greeting with a past."""

from pathlib import Path

LINE = (
    "I added a 400-line config because hello world has trust issues; "
    "a bash script printed it at 3 a.m. in 2019 and never called back."
)


def validate(line: str) -> str:
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 300:
        raise ValueError(f"entry length {len(line)} outside 1-300 chars")
    return line


def main() -> None:
    line = validate(LINE)
    target = Path("/output/entry.txt")
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(line + "\n", encoding="utf-8")
    except OSError:
        Path("./entry.txt").write_text(line + "\n", encoding="utf-8")
    print(line)
    print(len(line))


if __name__ == "__main__":
    main()
