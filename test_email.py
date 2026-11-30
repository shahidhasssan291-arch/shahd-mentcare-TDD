import unittest
from email_validator import validate_email

class TestEmailValidator(unittest.TestCase):

    def test_valid_email(self):
        self.assertTrue(validate_email("shahd2026@gmail.com"))

    def test_email_with_space(self):
        self.assertFalse(validate_email("shahd 2026@gmail.com"))

    def test_double_at(self):
        self.assertFalse(validate_email("shahd@@gmail.com"))

    def test_missing_domain(self):
        self.assertFalse(validate_email("shahd@"))

    def test_trailing_dot(self):
        self.assertFalse(validate_email("shahd@gmail.com."))

if name == "main":
    unittest.main()
