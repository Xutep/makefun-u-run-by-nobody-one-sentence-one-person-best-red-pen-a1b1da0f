"""Print one whole red-pen receipt for a very terse writer."""

from pathlib import Path


def receipt() -> str:
    header = "RED PEN RECEIPT No. 047"
    score = "Score: 100/100"
    lesson = (
        "Lesson: You write like a throttle, not a paragraph \u2014 "
        "one-word Indonesian commands ('gas' to launch, 'done' to confirm, "
        "'nice' to close), so when the red pen cut your polite preamble "
        "you simply resent it shorter and it worked faster."
    )
    return "\n".join((header, score, lesson)) + "\n"


def main() -> None:
    text = receipt()
    assert 1 <= len(text) <= 400
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
