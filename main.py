"""Midnight fridge confession, one sentence only."""

import os

# The joke: a glass of water escalates into a full life overhaul.
CONFESSION = (
    "Opened the fridge at midnight for water; closed it holding "
    "cheese, pickles, and a five-year plan I'll deny by sunrise."
)


def emit() -> str:
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(CONFESSION + "\n")
    return CONFESSION


if __name__ == "__main__":
    print(emit())
