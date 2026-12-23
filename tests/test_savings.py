"""Savings tests. Delete a test's skip line once you have built the function it checks."""

import pytest

from storage_archive_advisor.savings import first_year_net, yearly_savings


@pytest.mark.skip(reason="Week 1: build yearly_savings, then delete this line")
def test_yearly_savings():
    # 1,000 GB x ($0.20 - $0.05) x 12 months = $1,800
    assert yearly_savings(1000, 0.20, 0.05) == pytest.approx(1800)


@pytest.mark.skip(reason="Week 1: build first_year_net, then delete this line")
def test_first_year_net():
    # $1,800 - $100 move - $40 retrieval = $1,660
    assert first_year_net(1800, 100, 40) == pytest.approx(1660)


# Write checklist tests 10 to 12 here. See docs/week-1-checklist.md.
