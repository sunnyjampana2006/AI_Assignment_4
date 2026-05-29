# Task 1: Map Coloring Problem using CSP for Australia
# States/Territories: WA, NT, Queensland, SA, NSW, V, T

# ─────────────────────────────────────────────
# CSP Definition
# ─────────────────────────────────────────────

# Variables: the 7 regions
variables = ['WA', 'NT', 'SA', 'Queensland', 'NSW', 'V', 'T']

# Domains: each region can be one of 3 colors
colors = ['Red', 'Green', 'Blue']
domains = {var: list(colors) for var in variables}

# Constraints: adjacent regions must have different colors
# (edges in the adjacency graph)
neighbors = {
    'WA':         ['NT', 'SA'],
    'NT':         ['WA', 'SA', 'Queensland'],
    'SA':         ['WA', 'NT', 'Queensland', 'NSW', 'V'],
    'Queensland': ['NT', 'SA', 'NSW'],
    'NSW':        ['SA', 'Queensland', 'V'],
    'V':          ['SA', 'NSW'],
    'T':          []          # Tasmania – island, no land neighbors
}

# ─────────────────────────────────────────────
# Constraint check
# ─────────────────────────────────────────────

def is_consistent(var, value, assignment):
    """Return True if assigning value to var doesn't violate any constraint."""
    for neighbor in neighbors[var]:
        if neighbor in assignment and assignment[neighbor] == value:
            return False
    return True

# ─────────────────────────────────────────────
# Backtracking Search
# ─────────────────────────────────────────────

def backtracking_search(assignment, domains):
    # If every variable is assigned, we're done
    if len(assignment) == len(variables):
        return assignment

    # Choose the next unassigned variable (simple ordered selection)
    unassigned = [v for v in variables if v not in assignment]
    var = unassigned[0]

    for value in domains[var]:
        if is_consistent(var, value, assignment):
            assignment[var] = value
            result = backtracking_search(assignment, domains)
            if result is not None:
                return result
            del assignment[var]   # backtrack

    return None   # no solution found from this branch

# ─────────────────────────────────────────────
# Run & display
# ─────────────────────────────────────────────

print("=" * 50)
print("  Australia Map Coloring – CSP Solution")
print("=" * 50)

solution = backtracking_search({}, domains)

if solution:
    print("\nSolution found!\n")
    for region, color in solution.items():
        print(f"  {region:<15} →  {color}")

    # Verify no two neighbors share a color
    print("\nVerification:")
    all_ok = True
    for region, nbrs in neighbors.items():
        for nb in nbrs:
            if solution[region] == solution[nb]:
                print(f"  CONFLICT: {region} and {nb} are both {solution[region]}!")
                all_ok = False
    if all_ok:
        print("  All constraints satisfied! ✓")
else:
    print("No solution found.")
