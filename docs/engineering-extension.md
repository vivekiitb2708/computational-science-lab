# Simulate reversible coupled reactions with convergence checks

The opt-in module independently integrates both species in a closed reversible reaction. Tests compare equilibrium, conservation and convergence against the analytical solution. It is not a general stiff ODE solver. Personal exercise: derive the equilibrium and exact trajectory, then compare Euler/RK4 errors at three step sizes.

This is an AI-assisted draft implementation; validation and personal exercise are pending. Run the existing unittest discovery command. No new empirical results are claimed.
