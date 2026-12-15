# Deutsch Algorithm

Project Desciption: simulation of the Deutsch algorithm on a two-qubit circuit simulator written from scratch in NumPy, checked against Qiskit's Aer simulator.

Given a function f: {0, 1} → {0, 1}, the algorithm decides whether f is **constant** (f(0) = f(1)) or **balanced** (f(0) ≠ f(1)) with a single oracle call. Classically, this takes two evaluations of f.

## Setup

```bash
git clone https://github.com/Malik-Hinnawi/Project-13-Deutsch-Algorithm.git
cd Project-13-Deutsch-Algorithm
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Qiskit is only needed for the Aer comparison.

## Usage

```bash
python main.py                        # all four oracles, 100 shots each
python main.py --oracle 3 --shots 50  # one oracle, 50 shots
python main.py --plot                 # also show histograms
python main.py --aer                  # also run on Qiskit Aer
```

Output of `python main.py`:

```text
Oracle 1: 0 -> 100, 1 -> 0 (constant)
Oracle 2: 0 -> 100, 1 -> 0 (constant)
Oracle 3: 0 -> 0, 1 -> 100 (balanced)
Oracle 4: 0 -> 0, 1 -> 100 (balanced)
```

## How it works

Qubit 0 is the least significant bit (LSB) and qubit 1 is the most significant bit (MSB).

1. Start in |00⟩ and apply X to qubit 0.
2. Apply a Hadamard gate to both qubits.
3. Apply the oracle.
4. Apply a Hadamard gate to qubit 1.
5. Measure qubit 1: 0 means f is constant, 1 means f is balanced.

| Oracle | f(0) | f(1) | Type | Implementation | Expected result |
|---|---|---|---|---|---|
| 1 | 0 | 0 | Constant | I ⊗ I | 0 |
| 2 | 1 | 1 | Constant | I ⊗ X | 0 |
| 3 | 0 | 1 | Balanced | CNOT, controlled by qubit 1 | 1 |
| 4 | 1 | 0 | Balanced | (I ⊗ X) · CNOT, controlled by qubit 1 | 1 |

## Project structure

| File | Contents |
|---|---|
| `main.py` | Command-line entry point |
| `util.py` | `Gates` and `TwoQubitQuantumCircuit` classes |
| `deutsch.py` | Algorithm, oracles, multi-shot simulation and plotting |
| `deutsch_aer.py` | The same algorithm on Qiskit Aer |
| `tests/` | Tests for the simulator, the algorithm and the Aer comparison |
| `EE225_Phase2_final.ipynb` | Original notebook with explanations and plots |

## Tests

```bash
pytest
```

The Aer tests are skipped if Qiskit Aer is not installed.

## License

[MIT](LICENSE)
