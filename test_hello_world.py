"""Tests for hello_world.py. Run with: python3 -m unittest -v"""

import unittest

from hello_world import greet


class TestGreet(unittest.TestCase):
    def test_default_greeting(self):
        self.assertEqual(greet(), "Hello, World!")

    def test_named_greeting(self):
        self.assertEqual(greet("Mr"), "Hello, Mr!")


if __name__ == "__main__":
    unittest.main()
