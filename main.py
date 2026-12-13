"""Write a one-line bathroom mirror note to /output/entry.txt."""

import os

NOTE = "Morning, love: coffee's ready, your shirt's inside out, and I'd still pick you."


def write_note(path: str) -> None:
    """Write the note as exactly one UTF-8 line."""
    with open(path, "w", encoding="utf-8", newline="\n") as entry_file:
        entry_file.write(NOTE + "\n")


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        write_note(os.path.join("/output", "entry.txt"))
    except OSError:
        # Local fallback so a plain checkout can be tested without /output.
        write_note("entry.txt")


if __name__ == "__main__":
    main()
