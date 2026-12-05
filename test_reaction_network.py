import unittest

from reaction_network import simulate_reversible


class ReversibleTests(unittest.TestCase):
    def test_equilibrium(self):
        rows = simulate_reversible(1, 0, 0.3, 0.1, 50, 1000)
        self.assertAlmostEqual(rows[-1]["a"], 0.25, places=6)
        self.assertAlmostEqual(rows[-1]["b"], 0.75, places=6)

    def test_mass_conservation(self):
        for method in ("euler", "rk4"):
            rows = simulate_reversible(1, 0.2, 0.3, 0.1, 10, 100, method)
            self.assertLess(max(r["mass_error"] for r in rows), 1e-12)

    def test_convergence(self):
        for method, ratio in (("euler", 1.8), ("rk4", 14)):
            def error(steps):
                r = simulate_reversible(1, 0, 0.3, 0.1, 4, steps, method)[-1]
                return abs(r["a"] - r["exact_a"])
            self.assertGreater(error(20) / error(40), ratio)

    def test_zero_rate(self):
        self.assertEqual(simulate_reversible(2, 1, 0, 0, 3, 10)[-1]["a"], 2)

    def test_invalid_step(self):
        with self.assertRaises(ValueError):
            simulate_reversible(1, 0, 10, 2, 3, 1)
