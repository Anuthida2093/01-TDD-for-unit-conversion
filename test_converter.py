import csv
import os

import pytest

from converter import convert

HERE = os.path.dirname(__file__)
DATA_FILE = os.path.join(HERE, "test_data.csv")
ERROR_FILE = os.path.join(HERE, "test_errors.csv")
ROUNDTRIP_FILE = os.path.join(HERE, "test_roundtrip.csv")


def load_cases():
    cases = []
    with open(DATA_FILE, newline="") as f:
        for row in csv.DictReader(f):
            cases.append((float(row["value"]), row["from_unit"],
                          row["to_unit"], float(row["expected"])))
    return cases


def load_roundtrip_cases():
    cases = []
    with open(ROUNDTRIP_FILE, newline="") as f:
        for row in csv.DictReader(f):
            cases.append((float(row["value"]), row["from_unit"], row["to_unit"]))
    return cases


def load_error_cases():
    cases = []
    with open(ERROR_FILE, newline="") as f:
        for row in csv.DictReader(f):
            cases.append(pytest.param(float(row["value"]), row["from_unit"],
                                      row["to_unit"], id=row["description"]))
    return cases


@pytest.mark.parametrize("value, from_unit, to_unit, expected", load_cases())
def test_convert_from_data(value, from_unit, to_unit, expected):
    assert convert(value, from_unit, to_unit) == pytest.approx(expected, rel=1e-6)


@pytest.mark.parametrize("value, from_unit, to_unit", load_roundtrip_cases())
def test_convert_back_and_forth(value, from_unit, to_unit):
    there = convert(value, from_unit, to_unit)
    assert convert(there, to_unit, from_unit) == pytest.approx(value)


@pytest.mark.parametrize("value, from_unit, to_unit", load_error_cases())
def test_invalid_input_raises(value, from_unit, to_unit):
    with pytest.raises(ValueError):
        convert(value, from_unit, to_unit)
