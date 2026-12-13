"""The controlled finally reviews the controller."""

REVIEW = (
    "★★☆☆☆ He hoards 400 healing potions, dies to the first slime, "
    "then blames lag — I've respawned so often the save file "
    "greets me by name."
)


def review() -> str:
    assert len(REVIEW) <= 199 and "\n" not in REVIEW
    assert "potions" in REVIEW, "name the concrete player habit"
    return REVIEW


if __name__ == "__main__":
    print(review())
