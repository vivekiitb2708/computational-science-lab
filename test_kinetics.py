import math
import unittest
from kinetics import simulate, errors


class KineticsTests(unittest.TestCase):
    def test_initial_conditions(self):
        self.assertEqual(simulate()[0], {'time_s': 0, 'a': 1, 'b': 0, 'exact_a': 1})

    def test_known_euler_step(self):
        self.assertAlmostEqual(simulate(rate=0.2, duration=1, steps=1, method='euler')[-1]['a'], 0.8)

    def test_rk4_accuracy(self):
        self.assertLess(errors(simulate())['max_abs_error'], 1e-8)

    def test_half_life(self):
        row = simulate(rate=0.2, duration=math.log(2)/0.2)[-1]
        self.assertAlmostEqual(row['a'], 0.5, places=8)

    def test_mass_and_nonnegativity(self):
        for m in ('euler', 'rk4'):
            for row in simulate(initial=2.5, method=m):
                self.assertAlmostEqual(row['a'] + row['b'], 2.5)
                self.assertGreaterEqual(row['a'], 0)
                self.assertGreaterEqual(row['b'], 0)

    def test_zero_rate(self):
        self.assertTrue(all(r['a'] == 1 for r in simulate(rate=0)))

    def test_zero_initial(self):
        self.assertTrue(all(r['a'] == r['b'] == 0 for r in simulate(initial=0)))

    def test_zero_duration(self):
        self.assertTrue(all(r['a'] == 1 and r['time_s'] == 0 for r in simulate(duration=0)))

    def test_euler_convergence(self):
        coarse = errors(simulate(steps=50, method='euler'))['final_abs_error']
        fine = errors(simulate(steps=100, method='euler'))['final_abs_error']
        self.assertGreater(coarse/fine, 1.9)
        self.assertLess(coarse/fine, 2.1)

    def test_rk4_convergence(self):
        coarse = errors(simulate(steps=20))['final_abs_error']
        fine = errors(simulate(steps=40))['final_abs_error']
        self.assertGreater(coarse/fine, 14)
        self.assertLess(coarse/fine, 19)

    def test_rejects_bad_parameters(self):
        for kwargs in ({'rate': -1}, {'initial': float('nan')}, {'duration': float('inf')},
                       {'steps': 0}, {'steps': True}, {'steps': 1.5}, {'method': 'unknown'},
                       {'rate': 1, 'duration': 10, 'steps': 1}):
            with self.subTest(kwargs=kwargs), self.assertRaises(ValueError):
                simulate(**kwargs)

    def test_time_grid(self):
        rows = simulate(duration=2.3, steps=7)
        self.assertEqual(len(rows), 8)
        self.assertEqual(rows[-1]['time_s'], 2.3)
        self.assertTrue(all(a['time_s'] < b['time_s'] for a, b in zip(rows, rows[1:])))


if __name__ == '__main__':
    unittest.main()
