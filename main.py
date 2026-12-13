"""A disappointed customer's verdict on the human experience."""

REVIEW = (
    "Battery dies daily, knees forecast rain, brain replays a 2014 "
    "embarrassment at 3 a.m. — yet snacks and sunsets keep me subscribed. "
    "★★★☆☆"
)


def render() -> str:
    words = REVIEW.split()
    assert len(words) <= 25, f"review runs {len(words)} words"
    assert words[-1].startswith("★"), "must close on the star rating"
    return REVIEW


if __name__ == "__main__":
    print(render())
