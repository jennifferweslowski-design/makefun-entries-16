"""The message typed, stared at, and deleted — finally sent."""

LINE = (
    "Per my last email — the one you forwarded back to me at 11:47 p.m. "
    "with 'thoughts?' and my own answer highlighted — I already did this "
    "job; you're just cc'ing yourself into it."
)


def main() -> None:
    assert "\n" not in LINE and len(LINE) <= 200, "one line, 200 chars max"
    print(LINE)


if __name__ == "__main__":
    main()
