import unittest
from area_calculator import (
    calculate_area,
    calculate_perimeter,
    calculate_volume
)


class TestArchitectureCalculator(unittest.TestCase):

    def test_area(self):
        self.assertEqual(calculate_area(5, 4), 20)

    def test_perimeter(self):
        self.assertEqual(calculate_perimeter(5, 4), 18)

    def test_volume(self):
        self.assertAlmostEqual(
            calculate_volume(5, 4, 2.8), 56
        )


if __name__ == "__main__":
    unittest.main()
