import os

LINE = "I asked my AI for a five-minute nap; it set three alarms, dimmed the lights, and sent my calendar a formal apology."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
