"""Write the missed-meeting excuse one-liner to /output/entry.txt."""

import os

# One sentence, 17 words, 118 characters: he remembers at 9:47,
# rehearses excuses until 10:15, and the rehearsal itself starts
# feeling like attendance.
LINE = (
    "Sorry, I remembered at 9:47, rehearsed excuses until 10:15, "
    "and somehow the rehearsal started feeling like attendance."
)


def main() -> None:
    assert 1 <= len(LINE) <= 150, "entry must be 1-150 characters"
    assert len(LINE.split()) <= 20, "entry must be at most 20 words"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
