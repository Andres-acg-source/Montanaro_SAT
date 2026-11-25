# Dependencies and Environment Setup

This project implements the Montanaro Quantum Walk algorithm for backtracking acceleration. To run the simulation, you need a Python 3.8+ environment with the following libraries installed.

## Required Libraries

| Library | Version | Purpose |
| :--- | :--- | :--- |
| **NumPy** | $\ge 1.20.0$ | Linear algebra, matrix operations, and state vector manipulations. |
| **Qiskit** | $\ge 0.45.0$ | Quantum information tools, `Statevector` and `Operator` classes for simulation. |
| **Matplotlib** | $\ge 3.5.0$ | Generation of probability histograms and result visualization. |

## Installation

You can install all required dependencies using pip:

```bash
pip install numpy qiskit matplotlib
```

## Environment Notes
- The implementation uses `qiskit.quantum_info` for high-performance statevector simulation, which allows the algorithm to run on classical hardware without needing a physical quantum computer.
- For larger SAT problems, increasing the available RAM is recommended as the operator matrices grow exponentially with the number of qubits ($2^n \times 2^n$).
