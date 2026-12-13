#!/usr/bin/env python3
"""Print one line: the funniest excuse for being late."""

LINE = (
    "Sorry — my driver took a shortcut through a wedding, and I had to pose "
    "between the bride's parents for the family photo before we could leave."
)


def validate(line: str) -> str:
    """Return ``line`` unchanged, asserting it is a single non-empty line."""
    assert line.strip(), "excuse must not be empty"
    assert "\n" not in line, "excuse must be exactly one line"
    return line


def main() -> None:
    print(validate(LINE))


if __name__ == "__main__":
    main()
