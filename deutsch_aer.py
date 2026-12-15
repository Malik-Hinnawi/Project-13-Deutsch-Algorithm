"""Optional: the same algorithm on Qiskit's Aer simulator, for comparison."""

from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator


def deutsch_algorithm_aer(oracle, shots=100):
    """Run an oracle matrix from deutsch.py on Aer. Returns (counts, circuit)."""
    qc = QuantumCircuit(2, 1)

    qc.x(0)
    qc.h(0)
    qc.h(1)

    qc.unitary(oracle, [0, 1])  # Using our custom oracle matrix with qiskit

    qc.h(1)
    qc.measure(1, 0)

    simulator = AerSimulator()
    result = simulator.run(qc, shots=shots).result()
    counts = result.get_counts()

    return counts, qc
