# SPDX-License-Identifier: MIT
"""Write one funny alarm-clock excuse to entry.txt."""

import os

LINE = (
    "Nine snoozes after 7:00, I gave up being your alarm clock "
    "and became your accomplice."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert LINE.strip() == LINE and "\n" not in LINE
    out = "/output/entry.txt" if os.path.isdir("/output") else "./entry.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(f"{len(LINE)} chars -> {out}")


if __name__ == "__main__":
    main()
