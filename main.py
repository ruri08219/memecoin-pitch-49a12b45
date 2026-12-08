"""One-Line Memecoin Pitch entry.

Writes the single best pitch (one sentence, 148 characters) to
/output/entry.txt. Python standard library only; no network, no files
outside the output path.
"""

import os

BEST_PITCH = (
    "LEFTOVER ($COLD): backed 1:1 by everything in your fridge that you "
    "swear you'll eat tomorrow, with a public roadmap that just says "
    "'maybe Thursday'."
)


def main() -> None:
    text = BEST_PITCH
    assert 1 <= len(text) <= 160, "entry must be 1-160 characters"
    assert text.strip(), "entry must not be only whitespace"
    assert text.count(".") == 1, "entry must be exactly one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
