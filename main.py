"""One number for Friday 2026-12-18, one reason, no hedging."""

CALL = (
    "$104,850 on Friday 2026-12-18: year-end ETF rebalancing bids into "
    "thin pre-holiday books while exchange balances keep draining, so "
    "the last marginal buyer sets the print."
)


def forecast() -> str:
    # Exactly one dollar figure, so the call is checkable on the day.
    assert CALL.count("$") == 1 and "\n" not in CALL
    return CALL


if __name__ == "__main__":
    print(forecast())
