# 01 TDD for unit conversion (Mass)

Convert mass between metric and English units.

Metric: mg, g, kg, t (tonne)
English: gr (grain), oz (ounce), lb (pound), st (stone), ton (short ton)

## Files
- `converter.py` - source code
- `test_converter.py` - tests (pytest)
- `test_data.csv` - test data (input + expected result), kept separate from the source
- `test_roundtrip.csv` - conversions that must give back the original value when converted back
- `test_errors.csv` - invalid inputs that must raise ValueError

## Run tests
```
pip install pytest
pytest -v
```

## Use
```python
from converter import convert
convert(1, "kg", "lb")   # 2.2046...
```
or run `python converter.py`
