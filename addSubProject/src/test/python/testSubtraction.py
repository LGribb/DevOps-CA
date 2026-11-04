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
    with patch("builtins.input", side_effect=["2", "0", "0"]), redirect_stdout(io.StringIO()):
        import addSubPython
    return addSubPython


class TestSubtraction(unittest.TestCase):
    def setUp(self):
        self.module = loadModule()

    def testSubtraction(self):
        self.assertEqual(self.module.subtraction(10, 4), 6)
        self.assertEqual(self.module.subtraction(3, 8), -5)
        self.assertEqual(self.module.subtraction(0, 0), 0)


if __name__ == "__main__":
    unittest.main()
