"""Entry for the make.fun contest "Toddler's One-Line Negotiation".

Writes the confirmed one-line entry, in a toddler's voice, to
/output/entry.txt and prints it.
"""

ENTRY = (
    "I'm not stalling, my blanket just needs to hear the rest of the "
    "book or it gets scared."
)


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
