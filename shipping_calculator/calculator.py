from decimal import Decimal, DecimalException, ROUND_HALF_UP


ZONE_MULTIPLIERS = {
    "local": Decimal("1.0"),
    "regional": Decimal("1.5"),
    "national": Decimal("2.0"),
}


def _positive_decimal(value, name):
    try:
        number = Decimal(str(value))
    except (ValueError, DecimalException):
        raise ValueError(f"{name} must be a positive finite number") from None
    if not number.is_finite() or number <= 0:
        raise ValueError(f"{name} must be a positive finite number")
    return number


def calculate_shipping(
    weight,
    zone,
    dimensions=None,
    *,
    rate_per_lb=1,
    dimensional_divisor=139,
):
    """Return shipping cost as a Decimal rounded to cents.

    Weight is in pounds and optional dimensions are length, width, and height
    in inches. The greater of actual and dimensional weight is billed.
    """
    weight = _positive_decimal(weight, "weight")
    rate = _positive_decimal(rate_per_lb, "rate_per_lb")
    divisor = _positive_decimal(dimensional_divisor, "dimensional_divisor")
    if not isinstance(zone, str) or zone not in ZONE_MULTIPLIERS:
        raise ValueError(f"zone must be one of: {', '.join(ZONE_MULTIPLIERS)}")

    try:
        if dimensions is not None:
            if not isinstance(dimensions, (tuple, list)) or len(dimensions) != 3:
                raise ValueError("dimensions must contain length, width, and height")
            length, width, height = (
                _positive_decimal(value, name)
                for value, name in zip(dimensions, ("length", "width", "height"))
            )
            weight = max(weight, length * width * height / divisor)
        return (weight * rate * ZONE_MULTIPLIERS[zone]).quantize(
            Decimal("0.01"), rounding=ROUND_HALF_UP
        )
    except DecimalException:
        raise ValueError("values are too large to calculate a shipping cost") from None
