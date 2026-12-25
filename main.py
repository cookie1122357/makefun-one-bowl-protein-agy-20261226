"""Entry script for the One Bowl, Five Minutes: Best High-Protein Snack competition."""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")
ENTRY_TEXT = "Toss black beans, canned chicken, salsa and shredded cheese in a bowl; microwave 60 seconds until melty; top with Greek yogurt and avocado for a speedy, protein-heavy snack."


def main() -> None:
    """Write the competition entry text to /output/entry.txt."""
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY_TEXT + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
