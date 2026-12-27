"""Write the fridge's one-line verdict to the output file.

The joke is built as a tiny weekly timeline: good intentions arrive
on Sunday, reality files its report on Thursday, and the cheese is
the witness that never left the scene.
"""

from pathlib import Path

# Sunday: optimism goes shopping for a healthier future self.
SUNDAY_PURCHASE = "Every Sunday you buy salad for the new you"

# Thursday: the fridge, speaking as narrator, closes the case.
THURSDAY_CEREMONY = "every Thursday I hold its funeral"

# The punchline prop: the food the old self genuinely finished.
CHEESE_WITNESS = "beside the cheese the old you actually ate"


def build_line() -> str:
    """Stitch the weekly beats into one sentence with a semicolon hinge."""
    first_half = SUNDAY_PURCHASE
    second_half = f"{THURSDAY_CEREMONY} {CHEESE_WITNESS}"
    return f"{first_half}; {second_half}."


def check_line(candidate: str) -> None:
    """Keep the verdict to one line of 1-280 characters, newline included."""
    assert candidate.strip(), "line must not be blank"
    assert "\n" not in candidate, "line must not wrap onto a second row"
    assert 1 <= len(candidate) + 1 <= 280, "line plus newline must fit 280"


def main() -> None:
    line = build_line()
    check_line(line)
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(line + "\n", encoding="utf-8")
    print(line)
    print(f"characters: {len(line)}")


if __name__ == "__main__":
    main()
