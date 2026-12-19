# Quantum Coin Lab

[![Launch Live Simulator](https://img.shields.io/badge/Launch-Live%20Simulator-blue?style=for-the-badge)](https://quantum-coin-lab.streamlit.app/)

Quantum Coin Lab is an interactive Python project that introduces single-qubit circuits and explores how readout errors affect measurement results. The simulator runs on a classical computer rather than quantum hardware.

## How to run it

Use Python 3.10 or newer. On a Mac, open Terminal in this folder and run:

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python quantum_lab.py
```

The program runs six checks, prints four experiment results and saves two CSV files and a graph in `results/`. Running it again uses the same ten random seeds, so the results can be reproduced.

## Interactive dashboard

After installing the requirements above, run:

```sh
python -m streamlit run app.py
```

Enter gates separated by spaces, choose the number of shots and the readout error, then select Run circuit. An empty circuit starts and measures a qubit in state zero. The dashboard uses the same readout error rate in both directions and shows the recorded fractions of zeros and ones. The calibration checkbox displays the saved experiment graph if it exists. Otherwise, the dashboard explains how to generate it.

## How the simulator works

A qubit is stored as a list of two amplitudes. It starts as `[1, 0]`. The chance of measuring one is the squared magnitude of the second amplitude.

- H combines the two amplitudes; two H gates in a row undo each other.
- X swaps the amplitudes.
- Z changes the sign of the second amplitude.
- T changes the phase of the second amplitude by 45 degrees.
- M randomly measures the state and resets it to zero or one accordingly.

Each trial starts fresh. After the last gate, the program measures the qubit and may flip the recorded bit. `e0` is the chance of recording a one when the bit is zero; `e1` is the reverse. Intermediate measurements are ideal in this model.

The following examples can be run in a Python session opened from the project folder:

```python
from quantum_lab import run_trials
print(run_trials(["H"], 1000))
print(run_trials(["H", "H"], 1000))
print(run_trials(["H", "M", "H"], 1000))
print(run_trials(["H", "Z", "H"], 1000))
print(run_trials(["X"], 1000, 0.15, 0.15))
```

These return the fraction of recorded ones. Use `exit()` to leave Python.

## Experiment: Is calibration worth the shots?

The circuit is H, T, H. Without readout errors, the probability of measuring one is `(1 - 1/sqrt(2))/2`, or about 14.64%. Unlike a balanced circuit, this one can show the effect of symmetric readout errors on the average result.

There are two total budgets (100 and 2,000 shots) and two readout error settings (0% and 15% in each direction). Each of the four conditions is repeated 100 times for each random seed from 1 to 10. That gives 1,000 repeats per condition.

- Raw: use every shot to measure the target circuit.
- Calibrated: use 25% of the budget to measure known zero and one states, then use the other 75% for the target. At 100 shots, this means 12 known-zero shots, 13 known-one shots and 75 target shots. At 2,000 shots, it means 250, 250 and 1,500 shots.

If `p` is the ideal chance of measuring one, the expected recorded fraction is `e0 + (1 - e0 - e1)*p`. The program uses the measured calibration rates to reverse this relationship, then clips the corrected probability to the range from zero to one. If calibration cannot tell zero and one apart, the program counts that attempt as a failure and moves on. It keeps the raw result but leaves the failed correction out of the calibrated average. No extra shots are used to replace failed attempts.

The score is the average absolute difference between the estimated and ideal probability of one. Smaller is better.

## Results

Average absolute error in percentage points. The range in parentheses shows the lowest and highest average from the ten seeds, not a confidence interval.

| Total shots | Readout error | Raw mean (range) | Calibrated mean (range) |
|---:|---:|---:|---:|
| 100 | 0% | 3.02 (2.60–3.34) | 3.33 (2.79–3.71) |
| 100 | 15% | 10.57 (9.77–11.17) | 9.84 (8.10–10.79) |
| 2,000 | 0% | 0.63 (0.53–0.70) | 0.75 (0.62–0.82) |
| 2,000 | 15% | 10.60 (10.39–10.80) | 2.66 (2.45–2.86) |

![Experiment results](results/readout_experiment.png)

With 15% readout error and 2,000 shots, calibration lowered the average error from 10.60 to 2.66 percentage points. The improvement was much smaller at 100 shots. With no readout error, both methods gave about the same results, although the raw method had a slightly lower average and used more shots on the target circuit. The ranges overlap in both zero-error conditions.

None of the 4,000 calibration attempts failed. `results/seed_results.csv` contains the results for every seed, and `results/summary.csv` contains the averages, ranges and failure counts. The graph shows the mean and full range across seeds.

## What is still uncertain

The results come from one circuit, one calibration split and two readout error settings. The readout error stays constant throughout the experiment, and the gates and calibration state preparation are ideal. The correction might work differently with other circuits, noise rates or real devices. The ranges show how much the averages varied across the ten seeds; they do not establish statistical significance.

## Further exploration

Readers interested in extending the experiment can compare other circuits, error rates, and calibration splits. `LEARNING_LOG.md` provides an optional template for documenting experiments and observations.

## Exploring Relative Phase

This experiment explores how a Hadamard gate can distinguish between quantum states with identical initial measurement probabilities but different relative phases.

The two initial states are:

- State A: 0.8|0⟩ + 0.6|1⟩
- State B: 0.8|0⟩ − 0.6|1⟩

Both states initially have a 36% probability of measuring 1. After applying a Hadamard gate, their theoretical probabilities become 2% and 98%.

The experiment compares theoretical and simulated probabilities using 100, 1,000, and 10,000 shots.

![Relative phase experiment](results/phase_experiment.png)

[View experimental data and calculations](results/phase_results.xlsx)

To run the experiment:

```bash
python3 phase_experiment.py
```
