import streamlit as st
import matplotlib.pyplot as plt
from pathlib import Path
from quantum_lab import run_trials

st.title("Quantum Coin Lab")
st.write("Try quantum gates and see how measurement errors affect one qubit.")
st.caption("H: Hadamard | X: flip | Z: sign change | T: phase | M: measure")

circuit = st.text_input("Gates (separated by spaces)", "H T H")
shots = st.slider("Number of shots", 100, 2000, 1000, 100)
error = st.slider("Readout error (%)", 0, 30, 0) / 100

# Each run starts the qubit at zero.
if st.button("Run circuit"):
    gates = circuit.upper().split()
    if any(gate not in ["H", "X", "Z", "T", "M"] for gate in gates):
        st.error("Use only H, X, Z, T or M, separated by spaces.")
    else:
        p_one = run_trials(gates, shots, error, error)
        st.write(f"Recorded zero: {1 - p_one:.1%}")
        st.write(f"Recorded one: {p_one:.1%}")

        fig, ax = plt.subplots(figsize=(5, 3))
        ax.bar(["0", "1"], [1 - p_one, p_one])
        ax.set_ylim(0, 1)
        ax.set_ylabel("Fraction of shots")
        st.pyplot(fig)
        plt.close(fig)

st.caption("These results are simulated, not measurements from quantum hardware.")

if st.checkbox("Show calibration experiment"):
    graph = Path(__file__).resolve().parent / "results" / "readout_experiment.png"
    if graph.exists():
        st.image(str(graph))
        st.write("The experiment compares raw measurements with measurements corrected using calibration.")
    else:
        st.info("Run python quantum_lab.py to generate the experiment graph first.")

from phase_dashboard import show_phase_experiment
show_phase_experiment()
