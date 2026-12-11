import os

LINE = "Tell my charger it wasn't the cable \u2014 you just forgot me again."


def main():
    if not 1 <= len(LINE) <= 120:
        raise ValueError("line out of range")
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
