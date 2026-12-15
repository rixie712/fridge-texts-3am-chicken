import os

# Fridge text at 3am, first draft: fourth visit in 20 minutes is the tell.
ENTRY = "3:07 a.m. Fourth visit in 20 minutes. The leftovers haven't evolved. Eat the cold chicken or stop checking if it has forgiven you."


def main():
    """Write the entry where the judge expects it."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
