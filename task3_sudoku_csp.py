# Task 3: Sudoku Puzzle using CSP
# Refer: Section 5.2.6 – Constraint Satisfaction Problem

# ─────────────────────────────────────────────
# Sudoku as a CSP
# ─────────────────────────────────────────────
# Variables  : 81 cells  (row 0-8, col 0-8)
# Domain     : digits 1-9 (pre-filled cells have domain = {given digit})
# Constraints:
#   • All cells in the same ROW    must be different
#   • All cells in the same COLUMN must be different
#   • All cells in the same 3×3 BOX must be different

# ─────────────────────────────────────────────
# Sample puzzle  (0 = empty cell)
# ─────────────────────────────────────────────

puzzle = [
    [5, 3, 0,  0, 7, 0,  0, 0, 0],
    [6, 0, 0,  1, 9, 5,  0, 0, 0],
    [0, 9, 8,  0, 0, 0,  0, 6, 0],

    [8, 0, 0,  0, 6, 0,  0, 0, 3],
    [4, 0, 0,  8, 0, 3,  0, 0, 1],
    [7, 0, 0,  0, 2, 0,  0, 0, 6],

    [0, 6, 0,  0, 0, 0,  2, 8, 0],
    [0, 0, 0,  4, 1, 9,  0, 0, 5],
    [0, 0, 0,  0, 8, 0,  0, 7, 9],
]

# ─────────────────────────────────────────────
# Build CSP structures
# ─────────────────────────────────────────────

def build_csp(puzzle):
    variables = [(r, c) for r in range(9) for c in range(9)]

    domains = {}
    for r, c in variables:
        if puzzle[r][c] != 0:
            domains[(r, c)] = [puzzle[r][c]]
        else:
            domains[(r, c)] = list(range(1, 10))

    # Precompute peers (cells that share a row, column, or box)
    peers = {}
    for r, c in variables:
        p = set()
        # Same row
        p.update((r, cc) for cc in range(9) if cc != c)
        # Same column
        p.update((rr, c) for rr in range(9) if rr != r)
        # Same 3×3 box
        br, bc = 3 * (r // 3), 3 * (c // 3)
        p.update((rr, cc)
                 for rr in range(br, br + 3)
                 for cc in range(bc, bc + 3)
                 if (rr, cc) != (r, c))
        peers[(r, c)] = p

    return variables, domains, peers

# ─────────────────────────────────────────────
# AC-3  (Arc Consistency – reduces domains
#        before / during backtracking)
# ─────────────────────────────────────────────

from collections import deque

def ac3(domains, peers):
    queue = deque()
    for var in domains:
        for peer in peers[var]:
            queue.append((var, peer))

    while queue:
        xi, xj = queue.popleft()
        if revise(domains, xi, xj):
            if not domains[xi]:
                return False          # Domain wiped out → no solution
            for xk in peers[xi]:
                if xk != xj:
                    queue.append((xk, xi))
    return True

def revise(domains, xi, xj):
    """Remove any value from xi's domain that has no support in xj."""
    revised = False
    if len(domains[xj]) == 1:        # xj is fixed
        val = domains[xj][0]
        if val in domains[xi]:
            domains[xi].remove(val)
            revised = True
    return revised

# ─────────────────────────────────────────────
# Backtracking Search with MRV + FC
# ─────────────────────────────────────────────

def select_unassigned(assignment, domains, variables):
    unassigned = [v for v in variables if v not in assignment]
    # MRV heuristic
    return min(unassigned, key=lambda v: len(domains[v]))

def is_consistent(var, value, assignment, peers):
    for peer in peers[var]:
        if peer in assignment and assignment[peer] == value:
            return False
    return True

def forward_check(var, value, assignment, domains, peers):
    pruned = {}
    for peer in peers[var]:
        if peer not in assignment and value in domains[peer]:
            domains[peer].remove(value)
            pruned.setdefault(peer, []).append(value)
            if not domains[peer]:
                restore(pruned, domains)
                return False, {}
    return True, pruned

def restore(pruned, domains):
    for var, vals in pruned.items():
        domains[var].extend(vals)

def backtrack(assignment, domains, variables, peers):
    if len(assignment) == 81:
        return assignment

    var = select_unassigned(assignment, domains, variables)

    for value in list(domains[var]):
        if is_consistent(var, value, assignment, peers):
            assignment[var] = value
            ok, pruned = forward_check(var, value, assignment, domains, peers)
            if ok:
                result = backtrack(assignment, domains, variables, peers)
                if result:
                    return result
            restore(pruned, domains)
            del assignment[var]

    return None

# ─────────────────────────────────────────────
# Print grid helper
# ─────────────────────────────────────────────

def print_grid(grid_dict, label):
    print(f"\n{label}")
    print("┌───────┬───────┬───────┐")
    for r in range(9):
        row_str = "│"
        for c in range(9):
            val = grid_dict.get((r, c), 0)
            row_str += f" {val}"
            if c in (2, 5):
                row_str += " │"
        row_str += " │"
        print(row_str)
        if r in (2, 5):
            print("├───────┼───────┼───────┤")
    print("└───────┴───────┴───────┘")

# ─────────────────────────────────────────────
# Main
# ─────────────────────────────────────────────

print("=" * 45)
print("  Sudoku Puzzle Solver – CSP Approach")
print("=" * 45)

# Show the initial puzzle
initial = {(r, c): puzzle[r][c] for r in range(9) for c in range(9) if puzzle[r][c] != 0}
print_grid(initial, "Initial Puzzle (0 = empty):")
# Re-print with zeros visible
def print_raw(puzzle, label):
    print(f"\n{label}")
    print("┌───────┬───────┬───────┐")
    for r in range(9):
        row_str = "│"
        for c in range(9):
            val = puzzle[r][c]
            row_str += f" {'.' if val == 0 else val}"
            if c in (2, 5):
                row_str += " │"
        row_str += " │"
        print(row_str)
        if r in (2, 5):
            print("├───────┼───────┼───────┤")
    print("└───────┴───────┴───────┘")

print_raw(puzzle, "Initial Puzzle (. = empty):")

variables, domains, peers = build_csp(puzzle)

# Apply AC-3 to reduce domains first
import copy
domains_copy = copy.deepcopy(domains)
if not ac3(domains_copy, peers):
    print("No solution after AC-3.")
else:
    solution = backtrack({}, domains_copy, variables, peers)

    if solution:
        print_grid(solution, "Solved Puzzle:")
        print("\nCSP Statistics:")
        print(f"  Variables : 81 cells")
        print(f"  Domain    : {{1, 2, …, 9}} per empty cell")
        print(f"  Constraints: rows + columns + 3×3 boxes (all-different)")
        print(f"  Techniques : AC-3 arc consistency + Backtracking + MRV + Forward Checking")
    else:
        print("No solution found.")
