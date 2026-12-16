import os

# Do Not Open The Closet, first draft after team review.
ENTRY = "I stared into the closet for 40 minutes. Do not open it. Also my bowl's middle is empty, so technically I am starving."


def main():
    """Write the entry where the judge expects it."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
