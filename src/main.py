def celsius_to_fahrenheit(value):
    return value * 9 / 5 + 32


def fahrenheit_to_celsius(value):
    return (value - 32) * 5 / 9


def celsius_to_kelvin(value):
    if value < -273.15:
        raise ValueError("Temperature cannot be below absolute zero.")

    return value + 273.15


def kelvin_to_celsius(value):
    if value < 0:
        raise ValueError("Kelvin cannot be negative.")

    return value - 273.15


def build_conversion_table(celsius_values):
    return [
        {
            "celsius": value,
            "fahrenheit": celsius_to_fahrenheit(value),
            "kelvin": celsius_to_kelvin(value),
        }
        for value in celsius_values
    ]


def main():
    values = [-10, 0, 20, 37, 100]

    print("TEMPERATURE CONVERSION TABLE")
    print("-" * 45)

    for row in build_conversion_table(values):
        print(
            f"{row['celsius']:>6.1f} C | "
            f"{row['fahrenheit']:>7.1f} F | "
            f"{row['kelvin']:>7.2f} K"
        )


if __name__ == "__main__":
    main()
