"""Do Not Open The Closet.

A one-line text a cat would send at 3 A.M., written to the file the
judge reads. Revised so the entrypoint is plain, small, and clear.
"""

import os

# The whole entry: closet dread first, then the real emergency.
# The bowl joke lands last because every cat text is about food.
ENTRY = (
    "I stared into the closet for 40 minutes. Do not open it. "
    "Also my bowl's middle is empty, so technically I am starving."
)

OUTPUT_DIR = "/output"
OUTPUT_FILE = "entry.txt"


def write_entry():
    """Create the output folder and save the cat text inside it."""
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, OUTPUT_FILE)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    return path


def main():
    """Write the entry, then print it so a human can eyeball it.

    Printing matters: the judge reads the file, but a person
    running this by hand should see the cat text right away.
    """
    saved_to = write_entry()
    print(ENTRY)
    print(f"(saved to {saved_to})")


if __name__ == "__main__":
    main()
