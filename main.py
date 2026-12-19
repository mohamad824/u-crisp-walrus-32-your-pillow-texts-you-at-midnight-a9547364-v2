"""The Cold Side: a pillow finally texts back."""
import os

TEXT = (
    "You drooled on me, flipped me to the cold side, and still "
    "chose your phone. We need to talk about us."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT.strip() + "\n")


if __name__ == "__main__":
    main()
