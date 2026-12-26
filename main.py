ENTRY = "You packed for a beach, bought a snow globe, sat on me at the airport, then left me by the door for a week—unpack your choices."


def main():
    assert "\n" not in ENTRY and "\r" not in ENTRY, "ENTRY must be a single line"
    assert len(ENTRY) <= 160, f"ENTRY is {len(ENTRY)} characters, over the 160 limit"
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
