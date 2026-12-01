"""Numerical methods for the ideal irreversible reaction A -> B."""
import math


def simulate(initial=1.0, rate=0.2, duration=10.0, steps=100, method='rk4'):
    """Return time, A, B and exact A; time in s, concentration in mol/L.

    Require rate*dt <= 1 to keep both methods in a conservative
    nonnegative regime. This is a policy, not RK4's full stability limit.
    """
    if any(isinstance(v, bool) or not isinstance(v, (int, float)) or
           not math.isfinite(v) or v < 0 for v in (initial, rate, duration)):
        raise ValueError('initial, rate and duration must be finite nonnegative numbers')
    if type(steps) is not int or not 1 <= steps <= 100000:
        raise ValueError('steps must be an integer from 1 to 100000')
    if method not in ('euler', 'rk4'):
        raise ValueError('method must be euler or rk4')
    dt = duration / steps
    if rate * dt > 1:
        raise ValueError('Time step too large: increase steps until rate*duration/steps <= 1')
    a = initial
    rows = []
    for i in range(steps + 1):
        t = duration if i == steps else i * dt
        rows.append({'time_s': t, 'a': a, 'b': initial - a,
                     'exact_a': initial * math.exp(-rate * t)})
        if i == steps:
            break
        z = rate * dt
        # Euler and classical RK4 updates specialized to the linear ODE.
        factor = 1 - z if method == 'euler' else 1 - z + z*z/2 - z**3/6 + z**4/24
        a *= factor
    return rows


def errors(rows):
    return {'max_abs_error': max(abs(r['a'] - r['exact_a']) for r in rows),
            'final_abs_error': abs(rows[-1]['a'] - rows[-1]['exact_a'])}
