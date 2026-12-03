import os

ENTRY = "You ignored me at 20%, scrolled at 10%, and now at 1% you're sprinting for the charger like it's CPR \u2014 sorry, I already see a bright light, and it isn't your flashlight."


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except Exception:
        os.makedirs("./output", exist_ok=True)
        path = "./output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(f"Wrote entry ({len(ENTRY)} chars) to {path}")


if __name__ == "__main__":
    main()
