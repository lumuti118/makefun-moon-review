import os

TEXT = "Four billion years of tides, and the cleverest thing you did with my light was argue with strangers after midnight."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
