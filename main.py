import os

LINE = (
    "I don't die at 9:47 every night; I clock out for exactly one minute, because your TV wants 4K, "
    "your phone wants updates, and your doorbell has started streaming the neighbor's cat "
    "like it's breaking news."
)


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = "output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
