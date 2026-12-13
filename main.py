"""One excuse, enterprise grade."""

EXCUSE = (
    "I wasn't printing hello world, I was building the platform it "
    "deserves: 400 lines of config so we can A/B test the exclamation mark."
)


def excuse() -> str:
    # The joke only works if it stays one breath long.
    assert "\n" not in EXCUSE and "400" in EXCUSE
    return EXCUSE


if __name__ == "__main__":
    print(excuse())
