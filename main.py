import os

ENTRY = (
    "After four years of you slapping me face-down every nine minutes "
    "and mumbling 'five more minutes,' I finally believed you this "
    "morning and stopped interrupting."
)


def main():
    assert 1 <= len(ENTRY) <= 280, len(ENTRY)
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
