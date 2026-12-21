# Upload instructions

1. Create a new **public** GitHub repository named `quantum-algorithms-qiskit`.
2. Do not initialise it with a README, licence or `.gitignore` (these are included).
3. Extract the project ZIP and open a terminal in its folder.
4. Run:

```bash
git init
git add .
git commit -m "Add foundational quantum algorithms with Qiskit"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/quantum-algorithms-qiskit.git
git push -u origin main
```

Replace `YOUR-USERNAME` with your GitHub username.

Before presenting this as a completed experiment, run all four notebooks from top to bottom, run `pytest -q`, inspect the outputs and add only real figures/data to `results/`. A clean repository upload is not the same as experimentally validating every result.
