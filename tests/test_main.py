import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from main import (
    build_conversion_table,
    celsius_to_fahrenheit,
    celsius_to_kelvin,
    fahrenheit_to_celsius,
    kelvin_to_celsius,
)


class TemperatureConverterTests(unittest.TestCase):
    def test_celsius_and_fahrenheit(self):
        self.assertAlmostEqual(celsius_to_fahrenheit(0), 32.0)
        self.assertAlmostEqual(fahrenheit_to_celsius(212), 100.0)

    def test_kelvin_conversions(self):
        self.assertAlmostEqual(celsius_to_kelvin(0), 273.15)
        self.assertAlmostEqual(kelvin_to_celsius(273.15), 0.0)

    def test_conversion_table(self):
        table = build_conversion_table([0, 100])
        self.assertEqual(len(table), 2)
        self.assertAlmostEqual(table[1]["fahrenheit"], 212.0)

    def test_invalid_temperatures(self):
        with self.assertRaises(ValueError):
            celsius_to_kelvin(-300)

        with self.assertRaises(ValueError):
            kelvin_to_celsius(-1)


if __name__ == "__main__":
    unittest.main()
