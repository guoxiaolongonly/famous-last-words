import os

def last_words():
    """Confidence first, rollback deleted: the exact moment before it breaks."""
    parts = [
        "All 4,096 tests pass and it's a one-line diff,",
        "so I'll merge unreviewed",
        "and delete the rollback script to keep things tidy.",
    ]
    return " ".join(parts)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(last_words())


if __name__ == "__main__":
    main()
