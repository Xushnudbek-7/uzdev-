import unittest
from uzdev import normalize_phone


class TestNormalizePhone(unittest.TestCase):

    def test_nine_digit_number(self):
        self.assertEqual(
            normalize_phone("901234567"),
            "+998901234567"
        )

    def test_full_number(self):
        self.assertEqual(
            normalize_phone("+998 90 123 45 67"),
            "+998901234567"
        )

    def test_invalid_number(self):
        with self.assertRaises(ValueError):
            normalize_phone("12345")


if __name__ == "__main__":
    unittest.main()
