import numpy as np
import pytest

from util import Gates, TwoQubitQuantumCircuit


def test_initial_state():
    qc = TwoQubitQuantumCircuit()
    np.testing.assert_allclose(qc.state, [1, 0, 0, 0])


@pytest.mark.parametrize("qubit, expected", [
    (0, [0, 1, 0, 0]),
    (1, [0, 0, 1, 0]),  # the check from the notebook
])
def test_x_gate_flips_the_chosen_qubit(qubit, expected):
    qc = TwoQubitQuantumCircuit()
    qc.apply_one_bit_gate(Gates.X(), qubit)
    np.testing.assert_allclose(qc.state, expected)


def test_h_2q_is_h_on_both_qubits():
    np.testing.assert_allclose(Gates.H_2Q(), np.kron(Gates.H(), Gates.H()))


def test_measurement_collapses_the_state():
    qc = TwoQubitQuantumCircuit()
    qc.apply_one_bit_gate(Gates.H(), 1)
    np.testing.assert_allclose(qc.get_probabilities(1), [0.5, 0.5])

    result = qc.measure(1)
    assert qc.get_probabilities(1)[result] == pytest.approx(1)


def test_invalid_arguments_are_rejected():
    qc = TwoQubitQuantumCircuit()
    with pytest.raises(ValueError):
        qc.apply_one_bit_gate(Gates.H_2Q(), 0)
    with pytest.raises(ValueError):
        qc.apply_two_bit_gate(Gates.X())
    with pytest.raises(ValueError):
        qc.apply_one_bit_gate(Gates.X(), 2)
