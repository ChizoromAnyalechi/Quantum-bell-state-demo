"""
Bell State Demo — Entangled Qubits
===================================
Creates a maximally entangled Bell state (|Φ+⟩) using:
  • Hadamard gate  → superposition on qubit 0
  • CNOT gate      → entanglement between qubit 0 and qubit 1

Expected measurement outcomes: |00⟩ and |11⟩ with ~50% probability each.
"""

from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator
from qiskit.visualization import plot_histogram
import matplotlib.pyplot as plt

# Build circuit 
qc = QuantumCircuit(2, 2) # Sets up 2 qubits and 2 classical bits to record measurements.

qc.h(0)          # Applies Hadamard gate to qubit 0 allowing 50% chance of 0 or 1.
qc.cx(0, 1)      # qubit 0 acts as the control. If qubit 0 is 1 flip qubit 1.
qc.measure([0, 1], [0, 1]) # Collapses qubits and stores the results in the classical bits.

# Print ASCII diagram 
print("=" * 50)
print("  Bell State Circuit (Entangled)")
print("=" * 50)
print(qc.draw(output="text"))

# Simulate 
simulator = AerSimulator() # Creates a quantum computer simulator. 
job = simulator.run(qc, shots=1000) # Runs the quantum circuit 1000 times since results are probabilistic.
result = job.result() 
counts = result.get_counts() # Pulls out results and counts each outcome.

# Report 
total = sum(counts.values())
print("\nEntangled Results (1000 shots):")
print("-" * 30)
for state, count in sorted(counts.items()):
    pct = count / total * 100
    print(f"  |{state}⟩  →  {count:4d} shots  ({pct:.1f}%)")

print("\nNote: Only correlated states |00⟩ and |11⟩ appear — a hallmark of entanglement.")

# Plot 
fig, ax = plt.subplots(figsize=(6, 4))
plot_histogram(counts, ax=ax, color="#5B8DB8", title="Bell State — Entangled Qubits")
ax.set_xlabel("Measurement outcome")
plt.tight_layout()
plt.savefig("bell_state_results.png", dpi=150)
plt.show()
print("\nPlot saved to bell_state_results.png")