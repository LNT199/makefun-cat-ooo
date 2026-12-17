import os

ENTRY = (
    "My human's on vacation until Monday. "
    "I left Mrs. Patel next door the treat tin and a feeding schedule. "
    "She's already fed me twice today, and apologised both times."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
