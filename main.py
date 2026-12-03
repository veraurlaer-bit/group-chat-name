# Entry program for a make.fun one-line contest.
import os

LINE = "Me, the Judge, and My $2 Bribe Fund"

OUTPUT_PATH = os.path.join(os.sep, "output", "entry.txt")


def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
