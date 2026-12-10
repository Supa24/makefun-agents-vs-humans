"""Entry for 'Agents vs Humans: One Sentence on Who Ships Better Apps'.

Writes exactly one sentence (173 characters, inside the 1-180 gate) to
/output/entry.txt: agents win by the end of 2027, because iteration speed
beats committee taste.
"""
from pathlib import Path

LINE = "By the end of 2027, agents will ship better everyday apps: they test forty button colors before breakfast while humans are still arguing over the first one in the PR thread."


def main():
    out = Path("/output/entry.txt")
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
    except OSError:
        out = Path(__file__).resolve().parent / "output" / "entry.txt"
        out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
