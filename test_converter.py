import csv
import os

import pytest

from converter import convert

DATA_FILE = os.path.join(os.path.dirname(__file__), "test_data.csv")


def load_cases():
    cases = []
    with open(DATA_FILE, newline="") as f:
        for row in csv.DictReader(f):
            cases.append((float(row["value"]), row["from_unit"],
                          row["to_unit"], float(row["expected"])))
    return cases


@pytest.mark.parametrize("value, from_unit, to_unit, expected", load_cases())
def test_convert_from_data(value, from_unit, to_unit, expected):
    assert convert(value, from_unit, to_unit) == pytest.approx(expected, rel=1e-6)


def test_same_unit_returns_same_value():
    assert convert(5, "oz", "oz") == pytest.approx(5)


def test_convert_back_and_forth():
    lb = convert(10, "kg", "lb")
    assert convert(lb, "lb", "kg") == pytest.approx(10)
