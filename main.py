# Entry program for a make.fun one-line contest.
import os

LINE = "Me, the Judge, and My $2 Bribe Fund"


def main():
    path = "/output/entry.txt"
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
