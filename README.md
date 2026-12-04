# Computational Science Lab

[![Live Demo](https://img.shields.io/badge/Live_Demo-Launch_Kinetix-5965B0?style=for-the-badge)](https://vivekiitb2708.github.io/computational-science-lab/web/)

[![Python Tests](https://github.com/vivekiitb2708/computational-science-lab/actions/workflows/tests.yml/badge.svg)](https://github.com/vivekiitb2708/computational-science-lab/actions/workflows/tests.yml)

A Python reaction-kinetics toolkit comparing Euler and fourth-order Runge–Kutta (RK4) numerical integration against an analytical solution. Includes concentration profiles, numerical error measurements, CSV exports, and an SVG plot.

## Quick start (Windows)

Install Python 3.10 or newer. No external packages required.
Extract the ZIP first, open the folder containing `run.py`, then open Command Prompt in that folder.

```bat
py run.py
py -m unittest -v
```

On macOS/Linux use `python3` instead of `py`.
Open `results/comparison.svg` in a browser and `results/euler.csv` in a spreadsheet.

![Concentration comparison](results/comparison.svg)

## Model

Ideal, irreversible, first-order reaction **A → B**, with B initially zero:

- d[A]/dt = −k[A]
- Exact [A](t) = [A]₀ exp(−kt)
- [B](t) = [A]₀ − [A](t)

Time is in seconds, k in s⁻¹, and concentrations in mol/L. This is a synthetic numerical experiment, not measured laboratory data.

Euler uses A(next) = A(now)(1 − kΔt). Classical RK4, specialized to this linear equation, uses the fourth-degree update polynomial 1 − z + z²/2 − z³/6 + z⁴/24, where z = kΔt. This implementation is not a general-purpose ODE solver.

B is calculated by conservation, so the mass-balance test checks bookkeeping rather than an independently integrated second equation.

## Experiment

```bat
py run.py --rate 0.2 --duration 10 --steps 20 --output results_coarse
py run.py --rate 0.2 --duration 10 --steps 40 --output results_fine
```

Compare `summary.json` in the two folders. Halving the step size should approximately halve Euler error and reduce RK4 error by a factor of sixteen in the convergence regime, before floating-point error dominates.

## Verified default run

Executed on Python 3.12.14. All **12 unit tests passed**.
Default settings: initial concentration 1 mol/L, k = 0.2 s⁻¹, duration 10 s, 100 steps.

| Method | Maximum absolute error (mol/L) | Final absolute error (mol/L) |
|---|---:|---:|
| Euler | 0.0037097611 | 0.0027157273 |
| RK4 | 4.9875e-10 | 3.6696e-10 |

These results compare accuracy for this model and parameter set, not general performance or speed. The exact and RK4 curves nearly overlap at default settings.

## Files

- `kinetics.py`: simulation and error calculations.
- `run.py`: command-line interface and CSV/JSON/SVG exports.
- `test_kinetics.py`: known solution, half-life, convergence, invalid-input and boundary tests.
- `results/`: output from the verified default run.
- `LEARNING_GUIDE.md`: explanation and practical exercises.

## Limits

- Constant rate, fixed time step, no reverse reaction or temperature dependence.
- Finite nonnegative inputs only; 1–100000 steps.
- Requires kΔt ≤ 1 for both methods. This conservative constraint is not RK4's full stability interval.
- Zero duration produces repeated initial states; zero initial concentration produces zero profiles.
- Extreme magnitudes can exceed floating-point range; use physically reasonable scales.
- Running again in the same output folder overwrites reports.
- No fitting to experimental data, parameter extraction, or uncertainty estimates.


## Continuous integration

GitHub Actions is configured to run the unit tests on Windows and Ubuntu using Python 3.12. See the status badge above for the latest run. Synthetic data and tests do not establish production performance.

## Kinetix — interactive browser studio

Interactive first-order kinetics simulation: Euler, RK4 and exact curves, playback, custom inputs, error analysis, step refinement and CSV export. Browser inputs bounded to 2,000 steps; Python is authoritative.

The responsive website includes animated graphics, charts or evaluation bars, hover transitions and reduced-motion support. It is an AI-assisted educational implementation; no backend or API keys are required.

From the repository root, run `python -m http.server 8001 --bind 127.0.0.1` and open [http://127.0.0.1:8001/web/](http://127.0.0.1:8001/web/). Enable GitHub Pages from main / (root) in Settings → Pages to publish the live demo.

Run `node web/test.js` with Node.js 22 and Python installed. CI checks the original Python tests and the browser logic on Windows and Ubuntu. This is logic-level verification, not full browser interaction testing.
