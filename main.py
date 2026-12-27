"""One line: the fridge's funniest complaint about its owner.

The joke runs on a weekly calendar anyone recognises: Sunday's
salad bought for the 'new you', Thursday's quiet funeral for it,
held beside the cheese the old you actually ate. Specific days,
a specific food, and the punchline lands on the last word.
"""

import os

LINE = (
    'Every Sunday you buy salad for the new you; every Thursday I hold its funeral '
    'beside the cheese the old you actually ate.'
)


def main() -> None:
    line = LINE.strip()
    # Gate counts every character in the file, line end included,
    # so keep the line itself one short of the 280 cap.
    assert 1 <= len(line) <= 279, len(line)
    assert "\n" not in line
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")


if __name__ == "__main__":
    main()
