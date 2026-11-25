
import numpy as np

class SATOracle:
    """
    Implements the predicate P and heuristic h as defined by Montanaro.
    P: D -> {true, false, indeterminate}
    h: D -> {1, ..., n}
    """
    def __init__(self, variables, clauses):
        self.variables = variables # e.g., [1, 2, 3]
        self.clauses = clauses     # e.g., [[1, 2], [-1, 3], [-2, -3]]

    def predicate(self, assignment):
        """
        P(x) returns:
        - 'true': if x is a solution (all clauses satisfied).
        - 'false': if x cannot be extended to a solution.
        - 'indeterminate': otherwise.
        """
        # check for falsehood: if any clause is empty (all literals false), return 'false'
        # check for truth: if all clauses are satisfied, return 'true'
        
        remaining_clauses = []
        for clause in self.clauses:
            clause_satisfied = False
            simplified_clause = []
            for lit in clause:
                var = abs(lit)
                val = 1 if lit > 0 else 0
                if var in assignment:
                    if assignment[var] == val:
                        clause_satisfied = True
                        break
                    else:
                        continue # Literal is false, omit from simplified clause
                else:
                    simplified_clause.append(lit)
            
            if not clause_satisfied:
                if not simplified_clause:
                    return 'false' # Found an empty clause
                remaining_clauses.append(simplified_clause)
        
        if not remaining_clauses:
            return 'true' # All clauses satisfied
            
        return 'indeterminate'

    def heuristic(self, assignment):
        """
        h(x) returns the next variable index to branch on.
        """
        for v in self.variables:
            if v not in assignment:
                return v
        return None
