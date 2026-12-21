# Experiment Protocol

## Standard configuration
- Simulator: Qiskit Aer `AerSimulator`
- Shots: 2,048 by default
- Seed: 7
- Record Qiskit and Qiskit Aer versions.
- Run notebooks from a clean kernel and preserve the parameters used.

## Experiments

### Deutsch–Jozsa
Run constant and balanced oracles for several input sizes. Record circuits, counts, depth and operation counts. Explain why the all-zero outcome distinguishes the promised cases.

### Bernstein–Vazirani
Test all-zero, all-one and mixed secrets. Confirm that the most frequent output matches the secret.

### Grover
Use several marked bit strings and practical qubit counts. Plot marked-state success probability against iteration count, including zero iterations and the recommended count. Explain over-rotation.

### QFT
Inspect circuits at several sizes. Prepare nonzero computational-basis inputs and inspect complex statevector amplitudes. Be explicit about Qiskit's little-endian statevector indexing and the circuit's output swaps.

## Reporting
Only include results produced by actually running the notebooks. Do not invent experimental values. Export figures and data into `results/`, together with a short note describing parameters and software versions.
