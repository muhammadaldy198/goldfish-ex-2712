"""Write one funny line about typing dots that stop."""

import os

LINE = (
    "Sister's dots stopped at 7:18; her daughter had already named "
    "the goldfish after my ex."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140 and LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
