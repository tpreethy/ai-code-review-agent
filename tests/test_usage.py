from decimal import Decimal

from app.services.usage_service import calculate_cost


def test_calculate_cost():
    result = calculate_cost(10000, 2000)

    assert result == Decimal("0.04")


def test_zero_token_usage():
    result = calculate_cost(0, 0)

    assert result == Decimal("0")
