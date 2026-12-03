# Mass unit converter (metric <-> English units)
# every unit is converted to grams first, then to the target unit

TO_GRAMS = {
    # metric
    "mg": 0.001,
    "g": 1.0,
    "kg": 1000.0,
    "t": 1_000_000.0,       # metric tonne
}


def convert(value, from_unit, to_unit):
    grams = value * TO_GRAMS[from_unit]
    return grams / TO_GRAMS[to_unit]
