import subprocess
import sys


def run_cli(*args):
    return subprocess.run(
        [sys.executable, "-m", "shipping_calculator", *args],
        capture_output=True,
        text=True,
        check=False,
    )


def test_cli_calculates_dimensional_weight():
    result = run_cli(
        "--weight", "1", "--zone", "national", "--dimensions", "10", "10", "10"
    )
    assert result.returncode == 0
    assert result.stdout == "$14.39\n"


def test_cli_rejects_invalid_input():
    result = run_cli("--weight", "-1", "--zone", "local")
    assert result.returncode == 2
    assert "weight must be a positive finite number" in result.stderr
    assert "Traceback" not in result.stderr
