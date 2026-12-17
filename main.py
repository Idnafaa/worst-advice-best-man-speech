"""A confession in one line: advice followed, damage done.

The shape is quote, dash, consequence. The advice sounds breezy
in the quote; the consequence is a wedding toast gone wrong, and
the final word doubles it. Everything must fit 140 characters.
"""

import os

ADVICE = "'Wing the best-man speech, you're funnier unprepared'"
FALLOUT = "I raised a glass to the bride's ex, by name, twice."
LIMIT = 140


def confession():
    line = f"{ADVICE} — {FALLOUT}"
    if "\n" in line or not 1 <= len(line) <= LIMIT:
        raise ValueError(f"confession breaks the gate: {len(line)} chars")
    if "best-man" not in line or not line.endswith("twice."):
        raise ValueError("confession lost its scene or its closer")
    return line


def output_path():
    folder = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    return os.path.join(folder, "entry.txt")


def main():
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(confession() + "\n")


if __name__ == "__main__":
    main()
