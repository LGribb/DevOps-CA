import os
import sys


dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "main", "python"))
if dir not in sys.path:
    sys.path.insert(0, dir)

import io
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch


def loadModule():
    with patch("builtins.input", side_effect=["1", "0", "0"]), redirect_stdout(io.StringIO()):
        import addSubPython
    return addSubPython


class TestAddition(unittest.TestCase):
    def setUp(self):
        self.module = loadModule()

    def test_addition(self):
        self.assertEqual(self.module.addition(2, 3), 5)
        self.assertEqual(self.module.addition(-4, 10), 6)
        self.assertEqual(self.module.addition(0, 0), 0)


if __name__ == "__main__":
    unittest.main()
