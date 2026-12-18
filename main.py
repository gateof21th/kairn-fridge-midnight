import os

ENTRY = (
    "At midnight I open the fridge, hold a performance review for three "
    "condiments, and promote the ketchup to dinner."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 280
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
