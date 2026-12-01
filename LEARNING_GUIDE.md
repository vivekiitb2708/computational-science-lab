# Learn the model

1. Run `py run.py`. Open the plot. Orange is Euler; blue is RK4; black is exact.
2. A disappears and B forms. The rate constant controls how fast A disappears.
3. Double `--rate` from 0.2 to 0.4. The half-life decreases from about 3.47 s to 1.73 s.
4. Compare 20 and 40 steps at rate 0.2 and duration 10. Smaller steps improve accuracy but require more iterations.
5. Inspect `test_known_euler_step`: starting at 1, rate 0.2 and one second yields Euler's estimate 0.8. Exact decay is exp(-0.2), about 0.81873.
6. Explain why a negative concentration would be physically wrong and why the program rejects overly large time steps.

## Your first extension

Add a command-line option to report the analytical half-life ln(2)/k. For k=0, report that there is no finite half-life. Write tests for positive and zero rate before adding it to the README.

## Interview explanation

This project compares two numerical integration methods with an exact first-order decay solution. Error is measured against the exact concentration at each grid point. Tests check known values and how errors decrease as time steps shrink. The dataset is simulated; results do not represent a laboratory discovery.
