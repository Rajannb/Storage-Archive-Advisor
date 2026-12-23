"""All cost math lives here. Prices are dollars per GB per month."""

BYTES_PER_GB = 1_000_000_000


def total_gb(sizes_bytes: list[int]) -> float:
    """Add up file sizes and convert to GB (1 GB = 1,000,000,000 bytes)."""
    raise NotImplementedError("Week 1: build total_gb")


def yearly_savings(gb: float, current_price: float, archive_price: float) -> float:
    """GB archived x (current price - archive price) x 12.

    A negative answer is valid: it means archiving would cost more.
    Raise ValueError if any input is negative.
    """
    raise NotImplementedError("Week 1: build yearly_savings")


def first_year_net(yearly: float, move_cost: float, retrieval_cost: float) -> float:
    """Yearly savings minus the one-time move cost and the expected retrieval cost."""
    raise NotImplementedError("Week 1: build first_year_net")
