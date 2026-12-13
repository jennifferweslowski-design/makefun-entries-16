"""Testimony from the only witness awake at 3 a.m."""

TESTIMONY = (
    "3 a.m.: you ate your sister's labelled tiramisu 'so it wouldn't "
    "expire,' and at breakfast you'll blame Dad — I watched you lick "
    "the spoon clean."
)


def testify() -> str:
    assert len(TESTIMONY) <= 160, "the light gets 160 characters"
    for required in ("tiramisu", "expire", "blame Dad"):
        assert required in TESTIMONY, f"missing beat: {required}"
    return TESTIMONY


if __name__ == "__main__":
    print(testify())
