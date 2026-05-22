"""
Control Comparison — Independent (Non-Entangled) Qubits
========================================================
Applies a Hadamard gate to qubit 0 only.
Qubit 1 remains |0⟩ throughout — there is no entanglement.

Expected outcomes: |00⟩ and |10⟩ with ~50% probability each.
(Qubit 1 is always 0; qubit 0 is random.)
"""

from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator
from qiskit.visualization import plot_histogram
import matplotlib.pyplot as plt

# Build circuit 
qc = QuantumCircuit(2, 2) # Sets up 2 qubits and 2 classical bits to record results.

qc.h(0) # Applies Hadamard gate to qubit 0. Superposition means 5-% chance for for both 0 and 1.
qc.measure([0, 1], [0, 1]) # Stores qubit values in classical bits so they can be measured.

# Print ASCII diagram 
print("=" * 50)
print("  Non-Entangled Circuit (Control)")
print("=" * 50)
print(qc.draw(output="text"))

# Simulate  
simulator = AerSimulator() # Creates a simulation of a quantum computer.
job = simulator.run(qc, shots=1000) # Runs the quantum circuit 1000 times since results are probabilistic.
result = job.result()
counts = result.get_counts() # Pulls out results and counts each outcome. We expect |00⟩ and |10⟩ only since qubits are independent.

# Report 
total = sum(counts.values())
print("\nNon-Entangled Results (1000 shots):")
print("-" * 30)
for state, count in sorted(counts.items()):
    pct = count / total * 100
    print(f"  |{state}⟩  →  {count:4d} shots  ({pct:.1f}%)")

print("\nNote: Only |00⟩ and |10⟩ appear — qubit 1 is always 0, qubits are independent.")

# Plot 
fig, ax = plt.subplots(figsize=(6, 4))
plot_histogram(counts, ax=ax, color="#C47F6B", title="Independent Qubits — No Entanglement")
ax.set_xlabel("Measurement outcome")
plt.tight_layout()
plt.savefig("no_entanglement_results.png", dpi=150)
plt.show()
print("\nPlot saved to no_entanglement_results.png")