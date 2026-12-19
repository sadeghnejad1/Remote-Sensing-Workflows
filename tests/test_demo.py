import unittest
from src.demo import BASE,index,process
class Tests(unittest.TestCase):
    def test_index(self):
        self.assertAlmostEqual(index(.65,.1),.55/.75)
        self.assertIsNone(index(0,0))
        with self.assertRaises(ValueError): index(-1,.4)
        with self.assertRaises(ValueError): index(float("nan"),.4)
    def test_mask(self):
        r=process(BASE/"data"/"reflectance.csv")
        self.assertIsNone(r[2]["ndvi"]);self.assertIsNone(r[3]["ndwi"])
        self.assertLess(r[4]["ndvi"],0)
        self.assertEqual(len(r),5)
