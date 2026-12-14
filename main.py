"""What Your Phone Battery Really Thinks of You: one line, battery voice.

Writes the single entry line to /output/entry.txt
(gate: UTF-8, 1-200 characters; brief: one sentence, at most 25 words,
first-person voice of a phone battery at three percent).
"""
import os

LINE = (
    "Three percent left, but sure, film the sunset in 4K "
    "\u2014 my funeral could use the dramatic lighting."
)


def main() -> None:
    assert len(LINE.split()) <= 25, "brief limit is 25 words"
    assert 1 <= len(LINE.encode("utf-8")) <= 200, "gate is 1-200 UTF-8 chars"
    assert "\n" not in LINE and LINE.endswith("."), "one sentence, one line"
    assert LINE.count(".") == 1, "exactly one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
