import argparse

from .calculator import ZONE_MULTIPLIERS, calculate_shipping


def main(argv=None):
    parser = argparse.ArgumentParser(description="Calculate a shipping cost in dollars.")
    parser.add_argument("--weight", required=True, help="package weight in pounds")
    parser.add_argument("--zone", required=True, choices=ZONE_MULTIPLIERS)
    parser.add_argument(
        "--dimensions",
        nargs=3,
        metavar=("LENGTH", "WIDTH", "HEIGHT"),
        help="package dimensions in inches",
    )
    parser.add_argument("--rate-per-lb", default="1", help="base dollars per pound")
    parser.add_argument("--dimensional-divisor", default="139")
    args = parser.parse_args(argv)
    try:
        cost = calculate_shipping(
            args.weight,
            args.zone,
            args.dimensions,
            rate_per_lb=args.rate_per_lb,
            dimensional_divisor=args.dimensional_divisor,
        )
    except ValueError as exc:
        parser.error(str(exc))
    print(f"${cost}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
