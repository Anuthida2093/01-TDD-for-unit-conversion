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
