import unittest
import demo


class Acceptance(unittest.TestCase):
    def test_diagnosis(self):
        spans, metrics, slow = demo.profile()
        self.assertEqual(set(spans), {"lookup", "tax", "shipping"})
        self.assertEqual(slow, "shipping")
        self.assertEqual(max(metrics, key=lambda k: metrics[k][1]), slow)
        self.assertEqual(sum(x[0] for x in metrics.values()), 3)
