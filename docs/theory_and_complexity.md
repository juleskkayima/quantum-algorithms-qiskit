# Theory and Complexity

These concise notes accompany the four implementation notebooks.

## 1. Deutsch–Jozsa

Given oracle access to a Boolean function `f:{0,1}^n -> {0,1}`, promised to be either constant or balanced, determine which case holds.

The input register is placed in a uniform superposition and the ancilla in `|->`. The oracle produces phase kickback. A final Hadamard layer creates interference:

- Constant: input register is measured as `00...0` with certainty in the ideal circuit.
- Balanced: the all-zero result has probability zero in the ideal circuit.

**Query complexity:** one quantum oracle query. A deterministic classical algorithm can require up to `2^(n-1)+1` queries in the worst case under this promise. This is not a general end-to-end runtime comparison.

## 2. Bernstein–Vazirani

The hidden string `s` defines `f(x)=s·x (mod 2)`. The oracle uses a CNOT from each input qubit whose corresponding secret bit is 1 to the ancilla. Phase kickback and a final Hadamard layer reveal `s`.

- Quantum oracle queries: 1.
- Deterministic classical oracle queries: n in the standard setting.

The code uses human-readable, most-significant-bit-first strings.

## 3. Grover search

For `N=2^n` items with one marked item, Grover alternates a phase oracle and a diffuser (inversion about the mean). Each iteration rotates amplitudes toward the marked state.

A common near-optimal iteration count is approximately `floor((pi/4)*sqrt(N))`. Query complexity is `O(sqrt(N))` rather than `O(N)` for classical unstructured search: a quadratic, not exponential, improvement.

The oracle is assumed to be available as a query. Implementing and compiling it has a cost that must be considered.

## 4. Quantum Fourier Transform

For `N=2^n`, QFT maps:

`|x> -> (1/sqrt(N)) * sum_y exp(2*pi*i*x*y/N) |y>`

The standard exact circuit uses Hadamard gates, controlled phase rotations and swaps. Its controlled-operation count scales as `O(n^2)`. Approximate QFT can omit sufficiently small rotations.

QFT is a subroutine in phase estimation and Shor's algorithm. A histogram alone may not reveal the phase information in a transformed state; inspect complex amplitudes as well.

## Resource metrics

Record qubit count, circuit depth, operation counts, measurement shots, output counts and success probability. Circuit depth is not wall-clock runtime; transpilation, simulator overhead, hardware connectivity and noise also matter.
