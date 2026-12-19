import math
import streamlit as st
import matplotlib.pyplot as plt
from quantum_lab import apply_gate
from phase_experiment import sample_probability


def show_phase_experiment():
    st.header("Exploring Relative Phase")
    st.write("Compare two states that differ only in the sign of the second amplitude.")

    # Start with a probability and use square roots to normalize the state.
    probability = st.slider("Initial probability of measuring 1 (%)", 0, 100, 36) / 100
    shots = st.selectbox("Shots per state and measurement", [100, 1000, 10000], index=1)
    alpha = math.sqrt(1 - probability)
    beta = math.sqrt(probability)

    st.write(f"State A: {alpha:.4f}|0⟩ + {beta:.4f}|1⟩")
    st.write(f"State B: {alpha:.4f}|0⟩ − {beta:.4f}|1⟩")

    if st.button("Run phase experiment"):
        labels = []
        expected = []
        sampled = []

        # Measure each prepared state directly and after a Hadamard gate.
        for gate in ["Before H", "After H"]:
            for name, state in [("A", [alpha, beta]), ("B", [alpha, -beta])]:
                if gate == "After H":
                    state = apply_gate(state, "H")

                labels.append(name + "\n" + gate)
                expected.append(abs(state[1]) ** 2)
                sampled.append(sample_probability(state, shots))

        fig, ax = plt.subplots(figsize=(7, 4))
        positions = range(len(labels))
        ax.bar([x - 0.18 for x in positions], expected, 0.36, label="Theoretical")
        ax.bar([x + 0.18 for x in positions], sampled, 0.36, label="Simulated")
        ax.set_xticks(list(positions), labels)
        ax.set_ylim(0, 1)
        ax.set_ylabel("Probability of measuring 1")
        ax.legend()
        fig.tight_layout()
        st.pyplot(fig)
        plt.close(fig)

        st.caption("Each measurement uses a freshly prepared state. These are simulated results with ideal gates and readout.")
