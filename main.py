from pathlib import Path

ENTRY = "I spend all day going up and down, yet my real low point is watching you hit 'close' and sprint for my doors."


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
