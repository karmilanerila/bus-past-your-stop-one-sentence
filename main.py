import os

ENTRY = (
    "I saw you wave, but Mrs. Alvarez was carrying her husband's dentures "
    "home in a takeout soup cup, and one hard brake from me would have "
    "made him eat his own teeth."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 280
    # "Mrs." is the only internal period; the sentence ends at "teeth."
    assert ENTRY.endswith("teeth.") and ENTRY.count(".") == 2
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
