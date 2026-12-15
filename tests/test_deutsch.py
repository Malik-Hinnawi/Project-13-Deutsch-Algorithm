import pytest

from deutsch import ORACLES, deutsch_algorithm, run_deutsch

# Constant functions (oracles 1 and 2) give 0, balanced ones (3 and 4) give 1
EXPECTED = [(1, 0), (2, 0), (3, 1), (4, 1)]


@pytest.mark.parametrize("number, expected", EXPECTED)
def test_single_shot(number, expected):
    assert deutsch_algorithm(ORACLES[number]()) == expected


@pytest.mark.parametrize("number, expected", EXPECTED)
def test_100_shots(number, expected):
    assert run_deutsch(ORACLES[number](), 100) == [expected] * 100


@pytest.mark.parametrize("number, expected", EXPECTED)
def test_aer_gives_the_same_result(number, expected):
    pytest.importorskip("qiskit_aer")
    from deutsch_aer import deutsch_algorithm_aer

    counts, _ = deutsch_algorithm_aer(ORACLES[number](), shots=100)
    assert counts == {str(expected): 100}
