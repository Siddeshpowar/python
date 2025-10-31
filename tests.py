import unittest
import datetime
from utils import group_timestamps, generate_test_timestamps

class TestUtils(unittest.TestCase):
    def test_group_timestamps(self):
        data = ["12:00:00", "12:00:00", "13:00:00"]
        result = group_timestamps(data)
        self.assertEqual(result, {"12:00:00": 2, "13:00:00": 1})

    def test_generate_test_timestamps(self):
        result = generate_test_timestamps(3, 2)
        self.assertEqual(len(result.split(",")), 3)

if __name__ == "__main__":
    unittest.main()
