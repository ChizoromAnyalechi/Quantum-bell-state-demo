Quantum Bell State Demo (Qiskit)
Overview
This project demonstrates a foundational quantum computing experiment using Qiskit:
the creation of a Bell state (quantum entanglement) and a direct comparison
against a non-entangled control circuit.
Concepts explored:

Superposition — a qubit existing in multiple states simultaneously
Entanglement — two qubits whose measurement outcomes are perfectly correlated
Quantum measurement — collapsing a superposition to a classical result
Probabilistic simulation — running 1000 shots to observe outcome distributions


Project Structure
quantum-bell-state/
├── bell_state.py                  # Entangled Bell state circuit
├── bell_state_no_entanglement.py  # Control: superposition only, no entanglement
├── requirements.txt
└── README.md

Circuits
1. Bell State — Entangled Qubits (bell_state.py)
q_0: ──H──■──M──
          │
q_1: ─────X──M──
GatePurposeH (Hadamard)Puts qubit 0 into equal superposition of |0⟩ and |1⟩CX (CNOT)Flips qubit 1 whenever qubit 0 is |1⟩, creating entanglement
Expected results: ~50% |00⟩, ~50% |11⟩
The two qubits always agree — measuring one instantly determines the other.

2. Non-Entangled Control (bell_state_no_entanglement.py)
q_0: ──H──M──
q_1: ─────M──
Only the Hadamard is applied. Qubit 1 is never touched, so it stays |0⟩.
Expected results: ~50% |00⟩, ~50% |10⟩
Qubit 1 is always 0. The qubits are completely independent.

Key Insight
ScenarioPossible OutcomesCorrelation?Entangled (Bell state)00, 11✅ Always correlatedNon-entangled (control)00, 10❌ Qubit 1 always 0
Classical systems cannot replicate Bell state correlations — this is what makes
quantum entanglement fundamentally different.

How to Run
1. Install dependencies
bashpip install -r requirements.txt
2. Run the entangled Bell state circuit
bashpython bell_state.py
Prints the circuit diagram, outcome counts with percentages, and saves
bell_state_results.png.
3. Run the non-entangled comparison
bashpython bell_state_no_entanglement.py
Prints the control circuit, outcome counts, and saves
no_entanglement_results.png.

Sample Output
Entangled:
|00⟩  →  498 shots  (49.8%)
|11⟩  →  502 shots  (50.2%)
Non-entangled:
|00⟩  →  511 shots  (51.1%)
|10⟩  →  489 shots  (48.9%)

Technologies
ToolRoleQiskitQuantum circuit construction and transpilationQiskit AerHigh-performance quantum circuit simulatorMatplotlibHistogram visualisation of measurement outcomesPython 3.9+Runtime

Possible Extensions

Bloch sphere visualisation — show qubit state as a point on the unit sphere
All four Bell states — extend to |Φ-⟩, |Ψ+⟩, |Ψ-⟩
Quantum teleportation — build on entanglement to transfer qubit state
Noise modelling — add a noise model to simulate real hardware behaviour
Jupyter notebook — interactive step-by-step walkthrough with inline plots


Purpose
Built as an introductory exploration of quantum computing fundamentals —
demonstrating superposition, entanglement, and probabilistic simulation
using Python-based quantum tools.