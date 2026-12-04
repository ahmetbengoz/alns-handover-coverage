import unittest
from coverage_audit import complete, missing, restore, queue_eval, stress

class CoverageTests(unittest.TestCase):
    def test_completion(self):
        self.assertEqual(complete((-1, 0, -1), 2), (0, 0, 0))
    def test_restore(self):
        a = (0, 1, 2, 3)
        routes = [[0, 3]]
        self.assertEqual(missing(a, routes), [1, 2])
        self.assertEqual(restore(a, routes), [[0, 3, 1, 2]])
        self.assertEqual(routes, [[0, 3]])
    def test_counterexample(self):
        self.assertEqual(queue_eval([0, 1, 2, 3])["makespan"], 21)
        self.assertEqual(queue_eval([0, 3])["makespan"], 11)
        self.assertEqual(queue_eval([0, 3])["unserved"], 2)
        self.assertEqual(queue_eval([0, 3, 1, 2])["served"], 4)
    def test_small_exhaustive(self):
        row = stress(2, 3)
        self.assertEqual(row["states"], 108)
        self.assertEqual(row["incomplete_before"], 75)
        self.assertEqual(row["incomplete_after"], 0)

if __name__ == "__main__":
    unittest.main()
