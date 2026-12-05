"""Reversible first-order A <-> B with independently integrated species."""
import math


def simulate_reversible(a0, b0, forward, reverse, duration, steps, method="rk4"):
    """Rates in s^-1, concentrations in mol/L; fixed time step, closed system."""
    for value in (a0, b0, forward, reverse, duration):
        if type(value) not in (int, float) or not math.isfinite(value) or value < 0:
            raise ValueError("Expected finite nonnegative physical parameters")
    if type(steps) is not int or not 1 <= steps <= 100000:
        raise ValueError("Invalid step count")
    if method not in ("euler", "rk4"):
        raise ValueError("Unknown integration method")
    total = a0 + b0
    rate = forward + reverse
    dt = duration / steps
    if not math.isfinite(total) or not math.isfinite(rate) or rate * dt > 1:
        raise ValueError("Increase steps or rescale the parameters")
    equilibrium = total * (reverse / rate) if rate else a0

    def derivative(a, b):
        flux = forward * a - reverse * b
        return -flux, flux

    def offset(state, slope, scale):
        return tuple(v + scale * s for v, s in zip(state, slope))

    state = (a0, b0)
    rows = []
    for i in range(steps + 1):
        t = duration if i == steps else i * dt
        exact_a = equilibrium + (a0 - equilibrium) * math.exp(-rate * t) if rate else a0
        a, b = state
        if not all(math.isfinite(v) for v in state):
            raise ValueError("Numerical overflow")
        rows.append(dict(time_s=t, a=a, b=b, exact_a=exact_a,
                         mass_error=abs(a + b - total)))
        if i == steps:
            break
        k1 = derivative(*state)
        if method == "euler":
            state = offset(state, k1, dt)
        else:
            k2 = derivative(*offset(state, k1, dt / 2))
            k3 = derivative(*offset(state, k2, dt / 2))
            k4 = derivative(*offset(state, k3, dt))
            state = tuple(v + dt / 6 * (u + 2*w + 2*x + y)
                          for v, u, w, x, y in zip(state, k1, k2, k3, k4))
    return rows
