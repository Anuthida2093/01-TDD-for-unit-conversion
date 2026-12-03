# Tests for converter.py (unittest)
# test data (input + expected) is in tests/test_data.json

import json
import os
import sys
import unittest

# so "import converter" works when running: python -m unittest discover -v -s tests
TESTS_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(TESTS_DIR, "..", "src"))

from converter import convert


def load_data():
    with open(os.path.join(TESTS_DIR, "test_data.json"), encoding="utf-8") as f:
        return json.load(f)


DATA = load_data()


def tolerance(expected):
    # relative error 1e-6 (same as pytest.approx(rel=1e-6) before)
    return max(abs(expected) * 1e-6, 1e-12)


class TestConvert(unittest.TestCase):

    def check_cases(self, cases):
        for case in cases:
            with self.subTest(value=case["value"], from_unit=case["from_unit"],
                              to_unit=case["to_unit"]):
                # Act
                result = convert(case["value"], case["from_unit"], case["to_unit"])
                # Assert
                self.assertAlmostEqual(result, case["expected"],
                                       delta=tolerance(case["expected"]))

    def test_metric_units(self):
        # Arrange - mg, g, kg, t
        cases = DATA["metric"]
        # Act + Assert
        self.check_cases(cases)

    def test_english_units(self):
        # Arrange - gr, oz, lb, st, ton
        cases = DATA["english"]
        # Act + Assert
        self.check_cases(cases)

    def test_metric_and_english(self):
        # Arrange
        cases = DATA["metric_and_english"]
        # Act + Assert
        self.check_cases(cases)

    def test_zero_and_same_unit(self):
        # Arrange
        cases = DATA["zero_and_same_unit"]
        # Act + Assert
        self.check_cases(cases)


class TestRoundTrip(unittest.TestCase):

    def test_convert_back_and_forth(self):
        # Arrange
        cases = DATA["round_trip"]
        for case in cases:
            with self.subTest(value=case["value"], from_unit=case["from_unit"],
                              to_unit=case["to_unit"]):
                # Act
                there = convert(case["value"], case["from_unit"], case["to_unit"])
                back = convert(there, case["to_unit"], case["from_unit"])
                # Assert
                self.assertAlmostEqual(back, case["value"],
                                       delta=tolerance(case["value"]))


class TestInvalidInput(unittest.TestCase):

    def test_unknown_unit_raises(self):
        # Arrange
        cases = DATA["unknown_unit"]
        for case in cases:
            with self.subTest(note=case["note"]):
                # Act + Assert
                with self.assertRaises(ValueError):
                    convert(case["value"], case["from_unit"], case["to_unit"])

    def test_negative_value_raises(self):
        # Arrange
        cases = DATA["negative_value"]
        for case in cases:
            with self.subTest(note=case["note"]):
                # Act + Assert
                with self.assertRaises(ValueError):
                    convert(case["value"], case["from_unit"], case["to_unit"])


if __name__ == "__main__":
    unittest.main()
