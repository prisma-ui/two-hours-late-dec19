import os

LINE = "Boss, my alarm and I are in couples therapy now; it snoozed, I enabled it, "
LINE += "we're both arriving at 11 with donuts."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
