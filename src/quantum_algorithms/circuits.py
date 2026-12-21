"""Educational Qiskit implementations of four foundational algorithms."""
from __future__ import annotations
from math import floor, pi, sqrt
from typing import Dict
from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator

def _bits(value: str, name: str = "bit string") -> None:
    if not isinstance(value, str) or not value or set(value) - {"0", "1"}:
        raise ValueError(f"{name} must be a non-empty binary string.")

def simulate_counts(circuit: QuantumCircuit, shots: int = 2048, seed: int = 7) -> Dict[str, int]:
    """Simulate a measured circuit and return classical measurement counts."""
    if shots <= 0:
        raise ValueError("shots must be positive.")
    simulator = AerSimulator()
    compiled = transpile(circuit, simulator, seed_transpiler=seed)
    result = simulator.run(compiled, shots=shots, seed_simulator=seed).result()
    return result.get_counts()

def deutsch_jozsa_circuit(n: int, kind: str = "constant") -> QuantumCircuit:
    """Deutsch–Jozsa circuit for f(x)=0 (constant) or f(x)=x_0 (balanced)."""
    if n < 1:
        raise ValueError("n must be at least 1.")
    if kind not in {"constant", "balanced"}:
        raise ValueError("kind must be 'constant' or 'balanced'.")
    target = n
    qc = QuantumCircuit(n + 1, n, name=f"Deutsch-Jozsa-{kind}")
    qc.x(target)
    qc.h(range(n + 1))
    qc.barrier()
    if kind == "balanced":
        qc.cx(0, target)
    qc.barrier()
    qc.h(range(n))
    qc.measure(range(n), range(n))
    return qc

def classify_deutsch_jozsa(counts: Dict[str, int]) -> str:
    """Classify the promised function from measured input-register outcomes."""
    if not counts:
        raise ValueError("counts cannot be empty.")
    zero = "0" * len(next(iter(counts)))
    return "constant" if set(counts) == {zero} else "balanced"

def bernstein_vazirani_circuit(secret: str) -> QuantumCircuit:
    """Build Bernstein–Vazirani for an MSB-first secret string."""
    _bits(secret, "secret")
    n, target = len(secret), len(secret)
    qc = QuantumCircuit(n + 1, n, name="Bernstein-Vazirani")
    qc.x(target)
    qc.h(range(n + 1))
    qc.barrier()
    for display_index, bit in enumerate(secret):
        if bit == "1":
            qc.cx(n - 1 - display_index, target)
    qc.barrier()
    qc.h(range(n))
    qc.measure(range(n), range(n))
    return qc

def decode_bernstein_vazirani(counts: Dict[str, int]) -> str:
    if not counts:
        raise ValueError("counts cannot be empty.")
    return max(counts, key=counts.get)

def grover_iterations(n: int, marked_count: int = 1) -> int:
    """Near-optimal iteration count for N=2**n and marked_count solutions."""
    if n < 1:
        raise ValueError("n must be at least 1.")
    total = 2 ** n
    if not 1 <= marked_count <= total:
        raise ValueError("marked_count must be in [1, 2**n].")
    if marked_count == total:
        return 0
    return max(1, floor((pi / 4) * sqrt(total / marked_count)))

def _phase_oracle(marked: str) -> QuantumCircuit:
    """Flip the phase of the computational basis state specified MSB-first."""
    _bits(marked, "marked")
    n = len(marked)
    oracle = QuantumCircuit(n, name="Phase Oracle")
    for i, bit in enumerate(marked):
        if bit == "0":
            oracle.x(n - 1 - i)
    if n == 1:
        oracle.z(0)
    else:
        oracle.h(n - 1)
        oracle.mcx(list(range(n - 1)), n - 1)
        oracle.h(n - 1)
    for i, bit in enumerate(marked):
        if bit == "0":
            oracle.x(n - 1 - i)
    return oracle

def _diffuser(n: int) -> QuantumCircuit:
    diffuser = QuantumCircuit(n, name="Diffuser")
    diffuser.h(range(n))
    diffuser.x(range(n))
    if n == 1:
        diffuser.z(0)
    else:
        diffuser.h(n - 1)
        diffuser.mcx(list(range(n - 1)), n - 1)
        diffuser.h(n - 1)
    diffuser.x(range(n))
    diffuser.h(range(n))
    return diffuser

def grover_circuit(marked: str, iterations: int | None = None) -> QuantumCircuit:
    """Build Grover search for one marked basis state (MSB-first bit string)."""
    _bits(marked, "marked")
    n = len(marked)
    if iterations is None:
        iterations = grover_iterations(n)
    if iterations < 0:
        raise ValueError("iterations cannot be negative.")
    qc = QuantumCircuit(n, n, name="Grover Search")
    qc.h(range(n))
    oracle, diffuser = _phase_oracle(marked), _diffuser(n)
    for _ in range(iterations):
        qc.compose(oracle, inplace=True)
        qc.compose(diffuser, inplace=True)
    qc.measure(range(n), range(n))
    return qc

def qft_circuit(n: int, measure: bool = False) -> QuantumCircuit:
    """Build an n-qubit QFT using controlled-phase gates and output-order swaps."""
    if n < 1:
        raise ValueError("n must be at least 1.")
    qc = QuantumCircuit(n, n if measure else 0, name=f"QFT-{n}")
    for target in range(n):
        qc.h(target)
        for control in range(target + 1, n):
            qc.cp(pi / (2 ** (control - target)), control, target)
    for i in range(n // 2):
        qc.swap(i, n - 1 - i)
    if measure:
        qc.measure(range(n), range(n))
    return qc
