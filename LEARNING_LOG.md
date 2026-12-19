# Experiment and learning log

An optional record for readers exploring the simulator or repeating its experiments.

## Entry template

- Date:
- Circuit or experiment:
- Changes or concepts explored:
- Test method:
- Observations:
- Follow-up questions:

## Relative Phase and Quantum Interference

- Date: December 19, 2026
- Circuit or experiment: Comparison of two single-qubit states with opposite relative phases, before and after applying a Hadamard gate.
- Changes or concepts explored: Bra-ket notation, probability amplitudes, relative phase, and the relationship between interference and measurement outcomes.
- Test method: Compare theoretical measurement probabilities with simulated results using 100, 1,000, and 10,000 shots.
- Observations: Both states initially have a 36% probability of measuring 1. Applying a Hadamard gate changes their theoretical probabilities to 2% and 98%, revealing a previously unobservable difference.
- Follow-up questions: How does changing the initial amplitudes affect interference? How does increasing the number of shots affect the accuracy of the measured probabilities?

- Date: December 19, 2026
- Circuit or experiment: Interactive relative phase experiment
- Changes or concepts explored: Integrated the relative phase experiment into the Streamlit simulator, allowing users to adjust measurement probabilities and sample sizes.
- Test method: Compared measurement probabilities before and after applying a Hadamard gate.
- Observations: Quantum states with identical initial measurement probabilities can produce different results after applying a Hadamard gate because of their relative phase.
- Follow-up questions: How would measurement errors affect our ability to distinguish between these states?
