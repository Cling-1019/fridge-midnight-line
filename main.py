"""One line about opening the fridge at midnight."""

import os

LINE = (
    "I opened the fridge at midnight for water and somehow left "
    "with cheese, pickles, and a five-year plan I will deny "
    "by morning."
)


def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
