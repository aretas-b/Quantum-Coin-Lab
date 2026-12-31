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

## Calibration Budget Optimization

- Date: December 30, 2026
- Circuit or experiment: H-T-H circuit with varying calibration allocations.
- Changes or concepts explored: My original experiment reserved 25% of measurements for calibration, but I had not investigated whether that allocation was optimal. This experiment explores how dividing a fixed measurement budget between calibration and experimentation affects accuracy.
- Test method: Compared eleven calibration allocations ranging from 0% to 90%, using budgets of 100 and 2,000 measurements and a simulated 15% readout error rate. Each configuration was repeated 10,000 times using reproducible random seeds.
- Observations: Allocating 50% of measurements to calibration produced the lowest average error among the configurations tested for both budgets. At 2,000 measurements, average absolute error decreased from 2.60 percentage points at 25% calibration to 2.20 at 50%. Increasing the allocation further gradually reduced accuracy because fewer measurements remained for the experiment itself.
- Follow-up questions: Would the same allocation perform best under different error rates? How would asymmetric measurement errors or different quantum circuits affect the optimal allocation?

## Improving Research Communication

- Date: December 31, 2026
- Circuit or experiment: Quantum Coin Lab documentation and experimental results.
- Changes or concepts explored: Reorganized the README to make my research questions, methodology, and findings easier to understand for readers unfamiliar with quantum computing.
- Test method: Compared the summarized findings against the original experimental data and reviewed the organization of graphs, supporting files, and instructions.
- Observations: Presenting the results side by side made the difference between the two measurement budgets much clearer. I also realized how important it is to distinguish the findings of my original experiment from those of subsequent investigations.
- Follow-up questions: Could an interactive graph help readers understand how changing the calibration allocation affects accuracy across different measurement budgets?
