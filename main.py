"""A Dog's One-Line Yelp Review entry.

Four stars, honestly earned; the fifth stays withheld for bath day.
"""

from pathlib import Path

# Specifics over vibes: ball throws, shared fries, and apologies to
# bumped furniture earn the stars. Bath day costs the last one.
REVIEW = (
    "Four stars: my human throws the ball, shares the fries, and "
    "apologizes to furniture I bump into, but bath day remains a betrayal."
)
OUTPUT_PATH = Path("/output/entry.txt")


def save_entry(text: str) -> None:
    """Write the entry where the grader reads it, when writable."""
    try:
        OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
        OUTPUT_PATH.write_text(text, encoding="utf-8")
    except OSError:
        # Printing below still delivers the line on read-only runs.
        pass


def star_rating() -> int:
    # The review is generous but not bought: treats and apologies
    # raise the score, while soap and the hose cap it at four.
    return 4


def bath_day_penalty() -> int:
    """The single star withheld: soap, hose, and the look of betrayal."""
    return 5 - star_rating()


def main() -> None:
    assert star_rating() == 4
    assert bath_day_penalty() == 1
    save_entry(REVIEW)
    print(REVIEW)


if __name__ == "__main__":
    main()
