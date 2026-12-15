"""Utility classes: quantum gates and a two-qubit circuit simulator.

Qubit 0 is the least significant bit (LSB) and qubit 1 is the most significant
bit (MSB), so the state vector is ordered |q1 q0> = |00>, |01>, |10>, |11>.
"""

import numpy as np


class Gates:
    @staticmethod
    def X():
        return np.array([
            [0, 1],
            [1, 0]
        ], dtype=complex)

    @staticmethod
    def XOR_MSB():
        """CNOT with the MSB (qubit 1) as the control."""
        return np.array([
            [1, 0, 0, 0],
            [0, 1, 0, 0],
            [0, 0, 0, 1],
            [0, 0, 1, 0]
        ], dtype=complex)

    @staticmethod
    def XOR_LSB():
        """CNOT with the LSB (qubit 0) as the control."""
        return np.array([
            [1, 0, 0, 0],
            [0, 0, 0, 1],
            [0, 0, 1, 0],
            [0, 1, 0, 0]
        ], dtype=complex)

    @staticmethod
    def H():
        return (1 / np.sqrt(2)) * np.array([
            [1,  1],
            [1, -1]
        ], dtype=complex)

    @staticmethod
    def H_2Q():
        """Hadamard on both qubits (H tensor product H)."""
        return (1 / 2) * np.array([
            [1,  1,  1,  1],
            [1, -1,  1, -1],
            [1,  1, -1, -1],
            [1, -1, -1,  1]
        ], dtype=complex)

    @staticmethod
    def I():
        return np.array([
            [1, 0],
            [0, 1]
        ], dtype=complex)


class TwoQubitQuantumCircuit:
    def __init__(self):
        self.num_of_qubits = 2
        self.state = np.zeros(4, dtype=complex)
        self.state[0] = 1

    def print_state(self):
        print(self.state)

    def zero_projector(self):
        return np.array([
            [1, 0],
            [0, 0]
        ], dtype=complex)

    def one_projector(self):
        return np.array([
            [0, 0],
            [0, 1]
        ], dtype=complex)

    def apply_one_bit_gate(self, gate, qubit):
        if gate.shape != (2, 2):
            raise ValueError("One-qubit gate must be a 2x2 matrix")
        if qubit == 0:          # q0 is LSB
            full_gate = np.kron(Gates.I(), gate)
        elif qubit == 1:        # q1 is MSB
            full_gate = np.kron(gate, Gates.I())
        else:
            raise ValueError("qubit must be 0 or 1")
        self.state = self.state @ full_gate

    def apply_two_bit_gate(self, gate):
        if gate.shape != (4, 4):
            raise ValueError("Two-qubit gate must be a 4x4 matrix")
        self.state = self.state @ gate

    def normalize(self):
        norm = np.linalg.norm(self.state)
        if norm == 0:
            raise ValueError("Cannot renormalize a zero state")

        self.state = self.state / norm

    def get_probabilities(self, qubit):
        if qubit == 0:
            projector_0 = np.kron(Gates.I(), self.zero_projector())
            projector_1 = np.kron(Gates.I(), self.one_projector())
        elif qubit == 1:
            projector_0 = np.kron(self.zero_projector(), Gates.I())
            projector_1 = np.kron(self.one_projector(), Gates.I())
        else:
            raise ValueError("qubit must be 0 or 1")
        # Based on EE 225 notes, probability of |0> = <state| * (|0><0|) * |state>
        probability_0 = np.real(
            self.state.conj() @ projector_0 @ self.state
        )
        # Based on EE 225 notes, probability of |1> = <state| * (|1><1|) * |state>
        probability_1 = np.real(
            self.state.conj() @ projector_1 @ self.state
        )

        return probability_0, probability_1

    def get_result(self, qubit):
        probability_0, probability_1 = self.get_probabilities(qubit)

        probabilities = np.array([
            probability_0,
            probability_1
        ])

        probabilities = probabilities / probabilities.sum()

        return np.random.choice(
            [0, 1],
            p=probabilities
        )

    def measure(self, qubit):
        result = self.get_result(qubit)

        if result == 0:
            projector = self.zero_projector()
        else:
            projector = self.one_projector()

        self.apply_one_bit_gate(projector, qubit)
        self.normalize()

        return result
