from decimal import Decimal

import pytest

from shipping_calculator import calculate_shipping


@pytest.mark.parametrize(
    ("zone", "expected"),
    [("local", "2.00"), ("regional", "3.00"), ("national", "4.00")],
)
def test_weight_and_zone_rates(zone, expected):
    assert calculate_shipping(2, zone) == Decimal(expected)


def test_dimensional_weight_is_used_when_larger():
    assert calculate_shipping(1, "national", (10, 10, 10)) == Decimal("14.39")


def test_actual_weight_is_used_when_larger():
    assert calculate_shipping(10, "local", (1, 1, 1)) == Decimal("10.00")


def test_custom_rate_and_divisor():
    assert calculate_shipping(
        1, "regional", (10, 10, 10), rate_per_lb="2.50", dimensional_divisor=200
    ) == Decimal("18.75")


def test_rounding_is_half_up():
    assert calculate_shipping("1.005", "local") == Decimal("1.01")


@pytest.mark.parametrize("weight", [0, -1, "nan", "inf", "not a number", None])
def test_invalid_weight(weight):
    with pytest.raises(ValueError, match="weight"):
        calculate_shipping(weight, "local")


@pytest.mark.parametrize(
    ("kwargs", "message"),
    [
        ({"zone": "unknown"}, "zone"),
        ({"zone": []}, "zone"),
        ({"dimensions": (1, 2)}, "dimensions"),
        ({"dimensions": (1, 2, 0)}, "height"),
        ({"rate_per_lb": 0}, "rate_per_lb"),
        ({"dimensional_divisor": 0}, "dimensional_divisor"),
    ],
)
def test_invalid_options(kwargs, message):
    with pytest.raises(ValueError, match=message):
        calculate_shipping(1, **({"zone": "local"} | kwargs))
