from pathlib import Path

LINE = "Day three: I've built three status reports for the five-minute task I was actually asked to do, and I still haven't done it."

def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
