"""A tired wallet rates its owner."""

REVIEW = (
    "★☆☆☆☆ Held together by one card and spite: he pries me open at "
    "2 a.m. for sneakers, yet the gym membership I pay for hasn't "
    "seen him since March."
)


def verdict() -> str:
    assert len(REVIEW) <= 199 and REVIEW.startswith("★")
    return REVIEW


if __name__ == "__main__":
    print(verdict())
