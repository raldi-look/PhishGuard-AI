import unittest
from phishguard import features,inspect
class Tests(unittest.TestCase):
    def test_indicators(self):
        self.assertEqual(features("https://example.com"),[0]*7)
        self.assertEqual(features("http://192.0.2.1/verify")[1],1)
    def test_score(self):
        self.assertGreater(inspect("http://192.0.2.1/verify")["demo_score"],inspect("https://example.com")["demo_score"])
    def test_invalid(self):
        with self.assertRaises(ValueError): features("not a url")
