#!/usr/bin/env python3
"""Smart fridge group-chat line: witness-protection cake."""
import os

LINE = (
    "Family update, 2 AM, fourth opening: the cake is not missing, "
    "it's in witness protection, and he keeps interrogating the cheese."
)


def main():
    assert 1 <= len(LINE) <= 180, len(LINE)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)
    try:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE)
    except OSError:
        pass


if __name__ == "__main__":
    main()
