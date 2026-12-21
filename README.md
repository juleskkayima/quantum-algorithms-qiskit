# Quantum Algorithms with Qiskit

**Implementation, Simulation and Complexity Analysis of Fundamental Quantum Algorithms**

An educational and research-portfolio repository implementing four foundational quantum algorithms in Python using Qiskit 2.x and Qiskit Aer.

**Author:** Jules Kitenge Kiayima  
**Research interests:** Quantum algorithms, quantum computation, quantum machine learning foundations.

## Project scope

This repository studies how quantum circuits encode computational problems, how interference shapes measurement outcomes, and how circuit resources scale with input size.

| Algorithm | Main task | Key concept |
|---|---|---|
| Deutsch–Jozsa | Distinguish constant and balanced promised functions | Phase kickback and interference |
| Bernstein–Vazirani | Recover a hidden binary string | Parity oracle |
| Grover search | Find a marked item in an unstructured space | Amplitude amplification |
| Quantum Fourier Transform | Transform quantum-state amplitudes | Hadamard and controlled-phase gates |

**Scientific scope:** These are simulator-based educational implementations. This project does not claim a practical quantum advantage or demonstrate results on physical quantum hardware.

## Repository structure

```text
quantum-algorithms-qiskit/
├── README.md
├── LICENSE
├── CITATION.cff
├── pyproject.toml
├── requirements.txt
├── notebooks/
│   ├── 01_deutsch_jozsa.ipynb
│   ├── 02_bernstein_vazirani.ipynb
│   ├── 03_grovers_search.ipynb
│   └── 04_quantum_fourier_transform.ipynb
├── src/quantum_algorithms/
│   ├── __init__.py
│   └── circuits.py
├── tests/
│   └── test_algorithms.py
├── docs/
│   ├── theory_and_complexity.md
│   └── experiment_protocol.md
└── results/
```

## Quick start: Google Colab

1. Download the repository ZIP from GitHub or upload an individual notebook to Colab.
2. Open any notebook under `notebooks/`.
3. Run its installation cell.
4. Run all cells from top to bottom.

Each notebook is self-contained and installs its dependencies.

## Quick start: local computer

Python 3.10+ is recommended.

```bash
git clone https://github.com/YOUR-USERNAME/quantum-algorithms-qiskit.git
cd quantum-algorithms-qiskit

python -m venv .venv
# Windows PowerShell:
.venv\Scripts\Activate.ps1
# macOS/Linux:
source .venv/bin/activate

python -m pip install --upgrade pip
pip install -e ".[dev]"
pytest -q
```

## Reproducibility

- Simulator: Qiskit Aer `AerSimulator`.
- Default notebook shots: 2,048.
- Default simulator/transpiler seed: 7.
- Notebooks display circuits, counts, plots and interpretation.
- Measurement counts are finite-shot samples; exact frequencies can vary with shot count.

## Algorithm notes

### Deutsch–Jozsa
The notebook uses `f(x)=0` as a constant oracle and `f(x)=x_0` as a balanced oracle. In the ideal promise setting, one quantum oracle query distinguishes the two. The classical comparison is a query-complexity result, not a general practical runtime guarantee.

### Bernstein–Vazirani
For `f(x)=s·x mod 2`, the circuit encodes the hidden string in a phase oracle and recovers it after a final Hadamard layer. The notebook tests all-zero, all-one and mixed secrets.

### Grover search
The phase oracle marks one basis state; the diffuser performs inversion about the mean. The near-optimal iteration count for one marked item is approximately `(pi/4)*sqrt(N)`. Grover provides a quadratic query improvement for unstructured search in the ideal oracle model, not an exponential speedup.

### Quantum Fourier Transform
The circuit applies Hadamard gates, controlled phase rotations and swaps. QFT is a building block for algorithms such as phase estimation and Shor's algorithm; QFT alone does not factor an integer.

## Research questions

1. How do qubit count, circuit depth and gate counts change with input size?
2. How does Grover success probability change with iteration count?
3. How do finite measurement shots affect observed outcomes?
4. How does query complexity differ from total circuit implementation cost?
5. What additional costs arise from transpilation, connectivity and noise?

## Limitations and responsible interpretation

- Simulators execute on classical computers and become expensive as qubit count increases.
- Query complexity treats an oracle as a unit-cost query; constructing that oracle may be expensive.
- Circuit depth is not identical to wall-clock runtime.
- Noise-free simulator results do not predict physical-device performance.
- Do not claim quantum advantage based solely on a successful toy example.

## Suggested extensions

- Add noisy Aer simulations and compare ideal/noisy results.
- Compare transpiled gate counts and depths at different optimization levels.
- Study Grover search with multiple marked states.
- Add quantum phase estimation.
- Run on an available physical backend and report device, calibration context and limitations.

## References

- IBM Quantum Learning: https://learning.quantum.ibm.com/
- Qiskit documentation: https://docs.quantum.ibm.com/
- Qiskit Aer: https://qiskit.github.io/qiskit-aer/
- Nielsen, M. A. and Chuang, I. L., *Quantum Computation and Quantum Information*, Cambridge University Press.

## License

MIT. See `LICENSE`.
