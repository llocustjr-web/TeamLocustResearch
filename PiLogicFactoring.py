# Updated 2024-11-17 with ChatGPT and Luke Locust Jr.
# Refactored 2026-11-29: the Pi Logic implementation now lives in the
# shared PiLogic.py module. This file keeps Luke's original public names
# (pi_modular_factorization, factor_tree) and his original example, and
# simply re-exports them, so existing code that imports
# PiLogicFactoring keeps working while there is only one Pi Logic
# implementation to maintain.

from PiLogic import factor_tree, pi_modular_factorization

__all__ = ["pi_modular_factorization", "factor_tree"]

# Example Usage
if __name__ == "__main__":
    num = 24
    tree = factor_tree(num)
    print("Factor Tree:", tree)
