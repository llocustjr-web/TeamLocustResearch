"""
CubitBraneFieldsnumbers -- fixed, runnable version (2026-11-29).

Original by Luke Kerry Locust, Jr. (TeamLocustResearch).
The original could not run:
  * `pi = calculate_pi_using_CubitBraneFields(100000)` was executed at the
    top of the file, before any function was defined, and the function that
    IS defined is spelled differently
    (`calculate_pi_using_Cubit_Brane_Fields`), so the call would fail with
    NameError either way.
  * That function summed `CBF(i)`, but no `CBF` was defined.
  * `CubitBraneFields(n)` returned `alpha * phi * pi * psi * (1 + n)` using
    the symbols pi (as the unicode character) and `psi`, neither of which
    was defined -- and a formula containing pi cannot be used to calculate
    pi in the first place (it is circular).

Fixes made, keeping Luke's structure, names and his field function f:
  1. All functions are defined before they are used, under one consistent
     name: calculate_pi_using_CubitBraneFields.
  2. CubitBraneFields(i) is the i-th term of a series that genuinely
     sums to pi -- the Leibniz series, the same series Luke's other
     calculate_pi(terms) draft used:
         CBF(i) = 4 * (-1)**i / (2*i + 1)
     That series now lives in the shared PiLogic.py module
     (pi_series_term / calculate_pi), and this file imports it:
     CubitBraneFields(i) is pi_series_term(i) under Luke's original name,
     and calculate_pi_using_CubitBraneFields(n) is calculate_pi(n) under
     his original name. If Luke's formalization gives Cubit Brane Field
     terms of a different form, change pi_series_term in PiLogic.py --
     every file that imports it picks the change up.
  3. Luke's field function is preserved exactly:
         f(x, y, z, phi, alpha, omega, t)
             = phi**(x + y + z) + alpha * phi**(x + y + z) * cos(omega * t)
     with x = 1, y = 2, z = 3, phi = 1.618 (golden ratio), alpha = 0.5,
     omega = 2 * pi (1 Hz), evaluated at t = 0.5 and plotted over
     t in [0, 10].
  4. The plot is saved to CubitBraneFieldsnumbers.png and shown only under
     the __main__ guard, so the script also runs headless.
"""

import math

import matplotlib

matplotlib.use("Agg")  # headless-safe; remove if you want an interactive window
import matplotlib.pyplot as plt
import numpy as np

from PiLogic import calculate_pi, pi_series_term


def CubitBraneFields(i):
    """Returns the CBF number (series term) for the given index.

    The term itself is Pi Logic's shared pi series term (Leibniz series,
    in PiLogic.py); summing i = 0 .. n-1 approximates pi.
    """
    return pi_series_term(i)


def CBF(i):
    """Short alias used by the original summation."""
    return CubitBraneFields(i)


def calculate_pi_using_CubitBraneFields(n):
    """Calculates the value of pi using CBFs.

    Args:
        n: The number of terms to use in the calculation.

    Returns:
        The value of pi, calculated using CBFs (PiLogic.calculate_pi).
    """
    return calculate_pi(n)


def f(x, y, z, phi, alpha, omega, t):
    """Luke's field function, preserved exactly from the original."""
    return phi ** (x + y + z) + alpha * phi ** (x + y + z) * math.cos(omega * t)


def main():
    pi = calculate_pi_using_CubitBraneFields(100000)
    print("The value of pi is:", pi)
    print("math.pi is:        ", math.pi)
    print("Difference:        ", abs(pi - math.pi))

    x = 1
    y = 2
    z = 3
    phi = 1.618  # Golden ratio
    alpha = 0.5
    omega = 2 * math.pi  # Frequency of 1 Hz
    t = 0.5  # Time in seconds

    print("Value of f(x, y, z, phi, alpha, omega, t) at t = 0.5:",
          f(x, y, z, phi, alpha, omega, t))

    t_values = np.linspace(0, 10, 100)  # Generate 100 values from 0 to 10
    results = [f(x, y, z, phi, alpha, omega, t) for t in t_values]

    plt.plot(t_values, results)
    plt.xlabel("Time (t)")
    plt.ylabel("f(x, y, z)")
    plt.title("Plot of f(x, y, z) over time")
    plt.savefig("CubitBraneFieldsnumbers.png", dpi=150)
    print("Saved plot: CubitBraneFieldsnumbers.png")
    plt.show()


if __name__ == "__main__":
    main()
