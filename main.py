"""A 2 a.m. text from a bank account to its owner.

The account speaks for itself: precise about the time, the impulse
buy and the balance left behind, and quietly aware that rent is
coming due whether its owner is asleep or not.
"""

TEXT = (
    "Hi, it's your bank account. 2:07 a.m., a $327 inflatable hot tub, "
    "$12.04 left \u2014 congratulations, now we're both awake and rent "
    "is due Tuesday."
)


def main() -> None:
    assert len(TEXT) < 180, len(TEXT)
    print(TEXT)


if __name__ == "__main__":
    main()
