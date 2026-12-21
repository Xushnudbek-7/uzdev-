import unittest
from uzdev import normalize_phone, format_phone, get_operator_code, get_operator_name


class TestPhoneTools(unittest.TestCase):

    def test_nine_digit_number(self):
        self.assertEqual(normalize_phone("901234567"), "+998901234567")

    def test_full_number(self):
        self.assertEqual(normalize_phone("+998 90 123 45 67"), "+998901234567")

    def test_invalid_number(self):
        with self.assertRaises(ValueError):
            normalize_phone("12345")

    def test_invalid_operator(self):
        with self.assertRaises(ValueError):
            normalize_phone("921234567")

    def test_pretty_format(self):
        self.assertEqual(format_phone("901234567"), "+998 90 123 45 67")


    def test_operator_name(self):
        self.assertEqual(get_operator_name("901234567"), "Beeline")

    def test_operator_code(self):
        self.assertEqual(get_operator_code("901234567"), "90")


if __name__ == "__main__":
    unittest.main()
