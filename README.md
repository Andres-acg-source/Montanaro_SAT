# Execution Guide: Montanaro Quantum Walk Simulation

This guide explains how to run the implementation and interpret the results of the Quantum Walk speedup for backtracking.

## 1. Project Structure
- `main.py`: The entry point of the application.
- `oracle.py`: Contains the `SATOracle` class (defines the problem and the backtracking tree).
- `engine.py`: Contains the `MontanaroEngine` class (implements the quantum walk logic).

## 2. Running the Simulation
To execute the simulation, run the `main.py` script from the root of the folder:

```bash
python main.py
```

## 3. Customizing the Problem
You can modify the SAT problem by editing the `main()` function in `main.py`:

- **Variables**: Change the `variables` list to define the number of boolean variables.
- **Clauses**: Change the `clauses` list. 
  - A positive integer `x` represents the literal $x$.
  - A negative integer `-x` represents the literal $\neg x$.
  - Example: `[[1, 2], [-1, 3]]` represents $(x_1 \lor x_2) \land (\neg x_1 \lor x_3)$.

## 4. Understanding the Output
When you run the program, the following happens:
1. **Tree Discovery**: The system uses a DPLL-like approach to find all valid nodes in the backtracking tree.
2. **Operator Construction**: It builds the $R_A$ and $R_B$ matrices based on the tree topology.
3. **Quantum Walk**: It evolves the state $|r\rangle$ using the operator $U = R_B R_A$.
4. **Results**: 
   - The terminal will print the top nodes with the highest probability.
   - A histogram will appear showing the probability distribution across all nodes.
   - **Success**: If the algorithm is working, the "Solution Nodes" (marked nodes) should show a significant increase in probability compared to non-solution nodes.
