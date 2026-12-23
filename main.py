"""Empty Mug, 3 PM: One Text, 160 Characters.

A single text message from an empty mug, framed as a
performance review it never asked to give.
"""

MAX_LENGTH = 160

MESSAGE = (
    "Hi, it's your mug. 3 PM review: coffee 0/5, water 0/5, "
    "neglect: exceeds expectations. Refill by 3:05 or I report "
    "you to HR (the dishwasher)."
)


def main() -> None:
    """Print the mug's one text message."""
    assert len(MESSAGE) <= MAX_LENGTH, len(MESSAGE)
    print(MESSAGE)


if __name__ == "__main__":
    main()
