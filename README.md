# Quantum Coin Lab

A single-qubit Python simulator for exploring measurement errors and relative phase.

**[Launch the simulator](https://quantum-coin-lab.streamlit.app/)** · [Calibration graph](results/readout_experiment.png) · [Experiment notes](LEARNING_LOG.md)

## Can 75 measurements beat 100?

I set aside 25 of 100 measurements for **calibration**. By checking how often the simulator misread known 0s and 1s, I could correct the estimate from the remaining 75 measurements.

At a simulated 15% readout error rate, that 25% split gave a better estimate than using every measurement on the circuit.

| Measurements | Uncorrected error | Corrected error | Reduction |
|---:|---:|---:|---:|
| 100 | 10.57 | 9.84 | **7%** |
| 2,000 | 10.60 | 2.66 | **75%** |

*Error is the average distance from the true probability of a 1 (14.64%), in percentage points across 1,000 trials.*

When I turned off readout errors, calibration made the estimates slightly worse on average.

### Was 25% the best split?

Of the [11 splits I tested](calibration_sweep.py), **50%** gave the lowest average error at both 100 and 2,000 measurements. This result applies to one simulated circuit with a 15% error rate in both directions.

[View the data](results/summary.csv) · [Results by seed](results/seed_results.csv) · [Simulation code](quantum_lab.py)

## Try the phase experiment

In the [simulator](https://quantum-coin-lab.streamlit.app/), leave the initial probability at **36%** and select **Run phase experiment**. The two states differ by one sign. After a Hadamard gate, their chances of measuring a 1 shift from 36% each to **2% and 98%**.

[Phase graph](results/phase_experiment.png) · [Calculations](results/phase_results.xlsx) · [Experiment code](phase_experiment.py)

<details>
<summary><strong>Run locally with Python 3.10+</strong></summary>

Open the project folder in a macOS or Linux terminal.

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Press Ctrl+C to stop the app, then run any experiment below.

| Experiment | Command |
|---|---|
| Calibration, 10 fixed seeds × 100 trials | `python quantum_lab.py` |
| Calibration splits, 10,000 trials per setting | `python calibration_sweep.py` |
| Relative phase | `python phase_experiment.py` |

</details>
