# Quantum Coin Lab: testing relative phase
# Two states of a qubit can have the same measurement probabilities but different phases.
# This experiment compares their measurements before and after an H gate.

import random
from quantum_lab import apply_gate, measure


# Each shot measures the same prepared state and counts outcomes of 1.
def sample_probability(state, shots):
    ones = 0
    for _ in range(shots):
        ones += measure(state)
    return ones / shots


def compare_states(shots):
    positive = [0.8, 0.6]
    negative = apply_gate(positive, "Z")

    # Measure in the original basis, then compare after applying H.
    for name, state in [("Positive phase", positive),
                        ("Negative phase", negative)]:
        after_h = apply_gate(state, "H")

        direct_expected = abs(state[1]) ** 2
        direct_sampled = sample_probability(state, shots)
        h_expected = abs(after_h[1]) ** 2
        h_sampled = sample_probability(after_h, shots)

        print(name)
        print("  Direct measurement: expected {:.1%}, sampled {:.1%}"
              .format(direct_expected, direct_sampled))
        print("  After H:            expected {:.1%}, sampled {:.1%}"
              .format(h_expected, h_sampled))


if __name__ == "__main__":
    # A fixed seed makes the sampled results reproducible.
    random.seed(1)

    for shots in [100, 1000, 10000]:
        print("\nShots per measurement:", shots)
        print("Probabilities of measuring 1:")
        compare_states(shots)
