import unittest

N = 10

def add(a, b): return a + b

class TestCalc(unittest.TestCase):
    def test_add(self):
        self.assertEqual(add(N, N), 2 * N)

if __name__ == "__main__":
    print("Result:", add(N, N))
    unittest.main(argv=[''])
