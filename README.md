# Shipping calculator

A Python CLI and API for calculating shipping costs from package weight and zone.

## Installation

Requires Python 3.10 or later.

```sh
python -m pip install .
```

## Pricing

Weight is measured in pounds and dimensions in inches. If dimensions are
provided, dimensional weight is `length * width * height / 139`. The greater
of actual and dimensional weight is multiplied by the base rate ($1 per pound
by default) and the zone multiplier. The result is rounded to cents using
half-up rounding. No weight rounding is applied.

| Zone | Multiplier |
| --- | ---: |
| local | 1.0 |
| regional | 1.5 |
| national | 2.0 |

These are example rates, not carrier quotes. Weight, dimensions, rate, and
dimensional divisor must be positive finite numbers.

## CLI

```sh
shipping-calculator --weight 2 --zone regional
# $3.00
shipping-calculator --weight 1 --zone national --dimensions 10 10 10
# $14.39
```

Use `--rate-per-lb` or `--dimensional-divisor` to change the defaults. The
command also runs as `python -m shipping_calculator`; use `--help` for options.

## Python API

```python
from shipping_calculator import calculate_shipping

cost = calculate_shipping(1, "national", dimensions=(10, 10, 10))
print(cost)  # Decimal("14.39")
```

`calculate_shipping` returns a `Decimal`. It accepts optional keyword-only
`rate_per_lb` and `dimensional_divisor` arguments and raises `ValueError` for
invalid inputs.

## Tests

```sh
python -m pip install -e ".[test]"
python -m pytest
```
