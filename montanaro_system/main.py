
import numpy as np
from oracle import SATOracle
from engine import MontanaroEngine
from qiskit.visualization import plot_histogram
import matplotlib.pyplot as plt

def main():
    # 1. Define the SAT Problem
    # Formula: (x1 or x2) and (not x1 or x3) and (not x2 or not x3)
    variables = [1, 2, 3]
    clauses = [[1, 2], [-1, 3], [-2, -3]]
    
    print("Initializing SAT Oracle...")
    oracle = SATOracle(variables, clauses)
    
    # 2. Initialize Montanaro Engine
    print("Discovering the backtracking tree (DPLL)...")
    engine = MontanaroEngine(oracle)
    engine.discover_tree()
    
    print(f"Tree discovered. Total valid vertices: {len(engine.nodes)}")
    print(f"Solution nodes found: {engine.marked_nodes}")
    
    # 3. Build Quantum Operators
    print("Building RA and RB operators...")
    RA, RB = engine.build_operators()
    
    # 4. Run the Quantum Walk
    # We increase iterations to allow probability to concentrate
    iters = int(len(engine.nodes)**0.5)
    print(f"Running Quantum Walk for {iters} iterations...")
    final_state = engine.run_walk(RA, RB, iterations=iters)
    
    # 5. Analyze Results
    probs = final_state.probabilities_dict()
    
    print("\n--- Top Results ---")
    sorted_probs = sorted(probs.items(), key=lambda x: x[1], reverse=True)
    
    for binary_id, prob in sorted_probs[:5]:
        node_id = int(binary_id, 2)
        if node_id < len(engine.nodes):
            assignment = engine.nodes[node_id]
            print(f"Node {node_id} (ID {binary_id}): Prob={prob:.4f} | Assignment: {assignment}")
        else:
            print(f"ID {binary_id}: Prob={prob:.4f} | (Out of tree bounds)")
            
    plot_histogram(probs)
    plt.title(f"Montanaro Quantum Walk Results ({iters} iters)")
    plt.xlabel("Node ID (Binary)")
    plt.ylabel("Probability")
    plt.show()

if __name__ == "__main__":
    main()
