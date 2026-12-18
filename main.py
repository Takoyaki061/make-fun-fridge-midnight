import os

LINE = (
    "Opening the fridge at midnight, I found three pickles, half a lemon, "
    "and the audacity to call it a charcuterie board."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
