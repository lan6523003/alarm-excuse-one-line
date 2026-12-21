import os

LINE = "I didn't sleep through my alarm. In my dream I promoted it to manager, and its first act was approving my day off."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
