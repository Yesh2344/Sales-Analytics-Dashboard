import unittest
from utils.data_loader import load_data
from dataclasses import dataclass
from typing import List

@dataclass
class SalesData:
    region: str
    revenue: float
    product: str

class TestDataLoader(unittest.TestCase):
    def test_load_data(self):
        data = load_data()
        self.assertIsInstance(data, list)
        self assertIsNotNone(data)

if __name__ == "__main__":
    unittest.main()