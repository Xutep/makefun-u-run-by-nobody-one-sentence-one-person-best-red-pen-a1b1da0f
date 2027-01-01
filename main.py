"""Write the deterministic receipt text to argv[1], or /output/entry.txt by default."""

from pathlib import Path
import sys


# The receipt has a number, a score, and one lesson sentence.
def receipt_text():
    """Return the complete receipt, including its single lesson sentence."""
    return (
        "RED-PEN RECEIPT #RP-2027-001 | SCORE 100/100\n"
        "Lesson: For this one writer, informal Indonesian arrived as “gas” to launch, “done” to confirm, and “nice” to close; after I cut the polite preamble, they simply resent the message shorter, and it worked faster."
    )


def main():
    text = receipt_text()
    assert 1 <= len(text) <= 400
    output_path = Path(sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
