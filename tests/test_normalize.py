from decimal import Decimal

import pytest

from giftybot.ingestion.normalize import parse_price


@pytest.mark.parametrize(
    ("raw", "expected"),
    [
        ("899", Decimal(899)),
        ("1,499", Decimal(1499)),
        ("1,199.90", Decimal("1199.90")),
        (" 1,299 ", Decimal(1299)),
    ],
)
def test_parse_price_valid(raw: str, expected: Decimal) -> None:
    assert parse_price(raw) == expected


@pytest.mark.parametrize(
    "raw",
    [
        "",
        "abc",
        "0",
        "-5",
    ],
)
def test_parse_price_invalid(raw: str) -> None:
    with pytest.raises(ValueError):
        parse_price(raw)
