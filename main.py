import os

LINE = (
    "At midnight the fridge offered me three pickles, half a lemon, "
    "and just enough confidence to call it a charcuterie board."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
