
import numpy as np
from qiskit.quantum_info import Statevector, Operator

class MontanaroEngine:
    """
    Implements the Quantum Walk speedup for backtracking.
    Strict adherence to Montanaro's RA and RB operators.
    """
    def __init__(self, oracle):
        self.oracle = oracle
        self.nodes = [] 
        self.adj = {}    
        self.depths = {} 
        self.marked_nodes = [] 
        
    def discover_tree(self):
        self.nodes = []
        self.adj = {}
        self.depths = {}
        self.marked_nodes = []
        self._explore({}, 0)
        
    def _explore(self, assignment, depth):
        node_id = len(self.nodes)
        self.nodes.append(assignment.copy())
        self.depths[node_id] = depth
        self.adj[node_id] = []
        
        status = self.oracle.predicate(assignment)
        if status == 'true':
            self.marked_nodes.append(node_id)
            return node_id
        
        if status == 'false':
            return node_id
            
        var = self.oracle.heuristic(assignment)
        if var is not None:
            for val in [0, 1]:
                new_assign = assignment.copy()
                new_assign[var] = val
                if self.oracle.predicate(new_assign) != 'false':
                    child_id = self._explore(new_assign, depth + 1)
                    self.adj[node_id].append(child_id)
        return node_id

    def _ensure_unitary(self, mat):
        u, s, vh = np.linalg.svd(mat)
        return u @ vh

    def build_operators(self):
        """
        Constructs RA and RB as the sum of local reflections on disjoint subspaces.
        RA = I + sum_{x in A} (Dx - I)
        RB = I + sum_{x in B} (Dx - I)
        """
        T = len(self.nodes)
        num_qubits = int(np.ceil(np.log2(T)))
        dim = 2**num_qubits
        
        # Identity matrices as base
        RA = np.eye(dim, dtype=complex)
        RB = np.eye(dim, dtype=complex)
        
        for x_id in range(T):
            # Local reflection Dx
            # In Montanaro's algorithm:
            # If x is marked, Dx = I
            # If x is not marked, Dx = I - 2|yx><yx|
            if x_id in self.marked_nodes:
                Dx = np.eye(dim, dtype=complex)
            else:
                children = self.adj.get(x_id, [])
                nodes_involved = [x_id] + children
                deg = len(children)
                
                # Projector Pyx = |yx><yx|
                # |yx> = (1/sqrt(deg+1)) * sum_{i in nodes_involved} |i>
                # Therefore Pyx[i,j] = 1/(deg+1) for all i,j in nodes_involved
                Pyx = np.zeros((dim, dim), dtype=complex)
                val = 1.0 / (deg + 1)
                
                # Use numpy indexing for precision and efficiency
                ix = np.array(nodes_involved)
                Pyx[np.ix_(ix, ix)] = val
                
                Dx = np.eye(dim, dtype=complex) - 2 * Pyx
            
            # Global operators based on depth
            # RA: nodes at even depth; RB: nodes at odd depth
            if self.depths[x_id] % 2 == 0:
                RA += (Dx - np.eye(dim, dtype=complex))
            else:
                RB += (Dx - np.eye(dim, dtype=complex))
        
        return self._ensure_unitary(RA), self._ensure_unitary(RB)

    def run_walk(self, ra_mat, rb_mat, iterations=1):
        T = len(self.nodes)
        num_qubits = int(np.ceil(np.log2(T)))
        
        # Initial state |r> = |0...0> (Root is always node 0)
        # Corrected: Statevector.from_label expects a binary string of length num_qubits
        state = Statevector.from_label('0' * num_qubits)
        
        # Operator U = RB * RA
        # We wrap matrices in qiskit.quantum_info.Operator for compatibility with Statevector.evolve
        U = Operator(rb_mat) @ Operator(ra_mat)
        
        # Evolve the state: |psi_k> = U^k |psi_0>
        # Note: U**iterations is handled by the Operator class
        final_state = state.evolve(U**iterations)
        return final_state
