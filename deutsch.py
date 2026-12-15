"""Deutsch algorithm, its four oracles, and the multi-shot simulation."""

import matplotlib.pyplot as plt
import numpy as np

from util import Gates, TwoQubitQuantumCircuit


def oracle_1():
    """f(0) = 0, f(1) = 0 (constant): I tensor product I."""
    return np.kron(Gates.I(), Gates.I())


def oracle_2():
    """f(0) = 1, f(1) = 1 (constant): I tensor product X."""
    return np.kron(Gates.I(), Gates.X())


def oracle_3():
    """f(0) = 0, f(1) = 1 (balanced): CNOT with the MSB as control."""
    return Gates.XOR_MSB()


def oracle_4():
    """f(0) = 1, f(1) = 0 (balanced): (I tensor product X)(CNOT)."""
    x = np.kron(Gates.I(), Gates.X())
    y = Gates.XOR_MSB()
    return x @ y


ORACLES = {1: oracle_1, 2: oracle_2, 3: oracle_3, 4: oracle_4}


def deutsch_algorithm(oracle):
    """Run one shot. Returns 0 if f is constant and 1 if f is balanced."""
    qc = TwoQubitQuantumCircuit()
    qc.apply_one_bit_gate(Gates.X(), 0)  # qubit 0 is LSB
    qc.apply_two_bit_gate(Gates.H_2Q())
    qc.apply_two_bit_gate(oracle)
    qc.apply_one_bit_gate(Gates.H(), 1)  # qubit 1 is MSB

    result = qc.measure(1)  # We measure qubit 1 i.e. the MSB
    return result


def run_deutsch(oracle, n):
    """Run the algorithm for n shots and return the list of measurements."""
    results = []
    for _ in range(n):
        result = deutsch_algorithm(oracle)
        results.append(int(result))
    return results


def plot_results(results, title="Deutsch Algorithm Simulation Results"):
    """Show a histogram of the measurements returned by run_deutsch."""
    plt.hist(results, bins=[-0.5, 0.5, 1.5], rwidth=0.5)
    plt.xticks([0, 1])
    plt.xlabel("Measurement")
    plt.ylabel("Shots")
    plt.title(title)
    plt.show()
