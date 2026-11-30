"""
PiLogic -- the shared Pi Logic module for Team Locust Research.

Created 2026-11-29 by extracting the Pi Logic that was previously
re-invented, in different forms, inside PiLogicFactoring.py,
CubitBraneFieldsnumbers.py, ByteMathematics and LitGravityVis.
Now there is exactly one definition of each Pi Logic operation, and
every file imports it from here:

    from PiLogic import PiLogic, pi_modular_factorization, factor_tree

What lives here (and only here):
  * PI_DIGITS / PI_WEIGHTS -- the decimal digits of pi, as weights.
  * PiLogic -- a small helper object: weight(index) / digit(index).
  * pi_weight(index) -- module-level version of the same lookup.
  * pi_modular_factorization(num) -- Luke's pi-weighted factor filter
    (from PiLogicFactoring.py, updated version of 2024-11-17).
  * factor_tree(num) -- recursive factor tree built on it.
  * pi_series_term(i) / calculate_pi(terms) -- the Leibniz series for pi:
    term i is 4 * (-1)**i / (2*i + 1); the sum of the first n terms
    approaches pi. CubitBraneFieldsnumbers.py uses these as its
    Cubit Brane Field terms.

Luke's invariant from his formalization is respected throughout:
pi weights are lookups, never signed displacements -- there is no
negative-weight path anywhere in this module.

Original concepts and code by Luke Kerry Locust, Jr.
"""

import math

# Pi's expansion after the decimal point, and one weight per digit.
PI_DIGITS = str(math.pi)[2:]
PI_WEIGHTS = [int(digit) for digit in PI_DIGITS]


def pi_weight(index):
    """Pi-digit weight for an index, cycling through the digits of pi."""
    return PI_WEIGHTS[index % len(PI_WEIGHTS)]


class PiLogic:
    """Pi Logic helper: pi-digit weights by index.

    Used by LitGravityVis (PiBraneEmbeddedCells) and available to any
    other Team Locust file that needs pi weights.
    """

    def __init__(self):
        self.pi_digits = PI_DIGITS
        self.pi_weights = PI_WEIGHTS

    def digit(self, index):
        return self.pi_digits[index % len(self.pi_digits)]

    def weight(self, index):
        return pi_weight(index)


def pi_modular_factorization(num):
    """Pi-weighted factorization filter (Luke's Pi Logic, 2024-11-17).

    A divisor i of num is kept when num also divides by i + pi_weight(i).
    Returns the list of kept divisors, smallest first.
    """
    factors = []
    for i in range(2, num + 1):
        if num % i == 0:
            weight = pi_weight(i)
            if num % (i + weight) == 0:
                factors.append(i)
    return factors


def factor_tree(num):
    """Recursive factor tree using pi_modular_factorization.

    Returns a flat list like ['(', '2', '(', '2', '3', ')', ')'].
    A number whose pi-weighted factor list is empty is returned as a
    leaf, [str(num)] -- note this makes the filter selective: for some
    composites (e.g. 9) every true divisor is filtered out and the number
    is returned whole. That selectivity is Luke's original behaviour,
    preserved here, not silently 'fixed'.
    """
    if num == 1:
        return ["1"]

    factors = pi_modular_factorization(num)
    if not factors:
        return [str(num)]

    factor1 = factors[0]
    factor2 = num // factor1
    return ["("] + factor_tree(factor1) + factor_tree(factor2) + [")"]


def pi_series_term(i):
    """The i-th term of the Leibniz series for pi: 4 * (-1)**i / (2*i + 1)."""
    return 4.0 * (-1) ** i / (2 * i + 1)


def calculate_pi(terms):
    """Approximate pi as the sum of the first `terms` Leibniz terms."""
    total = 0.0
    for i in range(terms):
        total += pi_series_term(i)
    return total


if __name__ == "__main__":
    print("Pi digits:", PI_DIGITS)
    print("Pi weights:", PI_WEIGHTS)
    print("Factor tree for 24:", factor_tree(24))
    print("Pi from 100000 series terms:", calculate_pi(100000))
