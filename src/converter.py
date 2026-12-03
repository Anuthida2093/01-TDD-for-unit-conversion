# Mass unit converter (metric <-> English units)
# every unit is converted to grams first, then to the target unit

TO_GRAMS = {
    # metric
    "mg": 0.001,
    "g": 1.0,
    "kg": 1000.0,
    "t": 1_000_000.0,       # metric tonne
    # English (avoirdupois)
    "gr": 0.06479891,       # grain
    "oz": 28.349523125,     # ounce
    "lb": 453.59237,        # pound
    "st": 6350.29318,       # stone = 14 lb
    "ton": 907184.74,       # short ton (US) = 2000 lb
}


def convert(value, from_unit, to_unit):
    if from_unit not in TO_GRAMS:
        raise ValueError(f"unknown unit: {from_unit}")
    if to_unit not in TO_GRAMS:
        raise ValueError(f"unknown unit: {to_unit}")
    if value < 0:
        raise ValueError("mass can't be negative")

    grams = value * TO_GRAMS[from_unit]
    return grams / TO_GRAMS[to_unit]


if __name__ == "__main__":
    print("units:", ", ".join(TO_GRAMS))
    try:
        v = float(input("value: "))
        f = input("from: ").strip()
        t = input("to: ").strip()
        print(f"{v} {f} = {convert(v, f, t):.4f} {t}")
    except ValueError as e:
        print("error:", e)
