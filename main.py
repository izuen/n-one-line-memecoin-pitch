"""One-Line Memecoin Pitch — entry program.

Writes one sentence (<=160 chars) pitching an invented memecoin with a
completely straight face.
"""

import os

ENTRY = (
    "SnoreCoin ($SNORE): the memecoin that only pumps while its holders sleep, "
    "so holders finally have a financial reason to go to bed on time."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote /output/entry.txt ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
