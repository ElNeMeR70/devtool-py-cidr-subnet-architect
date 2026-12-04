import unittest
from core import inspect_cidr, detect_overlaps

class TestCidrArchitect(unittest.TestCase):
    def test_split_and_overlap(self):
        info = inspect_cidr("10.0.0.0/24", split_prefix=26)
        self.assertEqual(len(info["subnets"]), 4)
        self.assertEqual(info["usable_hosts"], 254)
        self.assertEqual(len(detect_overlaps(["10.0.0.0/24", "10.0.0.128/25", "192.168.1.0/24"])), 1)

if __name__ == "__main__":
    unittest.main()
