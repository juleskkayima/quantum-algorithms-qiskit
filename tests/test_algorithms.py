from quantum_algorithms import (
    deutsch_jozsa_circuit, bernstein_vazirani_circuit,
    grover_circuit, qft_circuit, simulate_counts,
    classify_deutsch_jozsa, decode_bernstein_vazirani,
    grover_iterations,
)

def test_deutsch_jozsa_constant():
    counts = simulate_counts(deutsch_jozsa_circuit(3, "constant"), shots=128)
    assert classify_deutsch_jozsa(counts) == "constant"

def test_deutsch_jozsa_balanced():
    counts = simulate_counts(deutsch_jozsa_circuit(3, "balanced"), shots=128)
    assert classify_deutsch_jozsa(counts) == "balanced"

def test_bernstein_vazirani_recovers_secret():
    secret = "1011"
    counts = simulate_counts(bernstein_vazirani_circuit(secret), shots=128)
    assert decode_bernstein_vazirani(counts) == secret

def test_grover_circuit_dimensions():
    circuit = grover_circuit("10")
    assert circuit.num_qubits == 2
    assert circuit.num_clbits == 2

def test_qft_dimensions():
    assert qft_circuit(4).num_qubits == 4
    assert qft_circuit(4, measure=True).num_clbits == 4

def test_grover_iteration_validation():
    assert grover_iterations(3) >= 1
