# 01 TDD for unit conversion (Mass)

Convert mass between metric and English units.

Metric: mg, g, kg, t (tonne)
English: gr (grain), oz (ounce), lb (pound), st (stone), ton (short ton)

## Files
```
src/converter.py          source code
tests/__init__.py
tests/test_converter.py   tests (unittest)
tests/test_data.json      test data (input + expected), kept separate from the code
.vscode/settings.json     VS Code uses unittest, looks for tests in ./tests
.env                      PYTHONPATH = src
```

test_data.json groups:
- `metric`, `english`, `metric_and_english`, `zero_and_same_unit` - value + expected result
- `round_trip` - converting there and back must give the original value
- `unknown_unit`, `negative_value` - must raise ValueError

## Run tests
```
python -m unittest discover -v -s tests
```
Result: `Ran 7 tests` / `OK` (7 test methods, 26 cases checked with `self.subTest`)

## Use
```python
from converter import convert
convert(1, "kg", "lb")   # 2.2046...
```
or run `python src/converter.py`
