import unittest

from greeting import format_greeting


class FormatGreetingTests(unittest.TestCase):
    def test_formats_name(self) -> None:
        self.assertEqual(format_greeting("Ada"), "Hello, Ada!")

    def test_trims_surrounding_whitespace(self) -> None:
        self.assertEqual(format_greeting("  Ada  "), "Hello, Ada!")

    def test_rejects_empty_name(self) -> None:
        with self.assertRaisesRegex(ValueError, "name must not be empty"):
            format_greeting("   ")


if __name__ == "__main__":
    unittest.main()
