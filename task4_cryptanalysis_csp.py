# Task 4: Crypt-Analysis Puzzle – CSP
#
# Fig 5.2a (AIMA / Russell & Norvig) is the classic:
#
#       S E N D
#   +   M O R E
#   ---------
#     M O N E Y
#
# Each letter represents a unique digit (0-9).
# Leading digits S and M must be non-zero.
#
# This is modelled and solved as a CSP.

# ─────────────────────────────────────────────
# CSP Definition
# ─────────────────────────────────────────────

# Variables: each unique letter
variables = ['S', 'E', 'N', 'D', 'M', 'O', 'R', 'Y']

# Domain: digits 0-9 for all; S and M cannot be 0
domains = {
    'S': list(range(1, 10)),   # leading digit – no zero
    'M': list(range(1, 10)),   # leading digit – no zero
    'E': list(range(0, 10)),
    'N': list(range(0, 10)),
    'D': list(range(0, 10)),
    'O': list(range(0, 10)),
    'R': list(range(0, 10)),
    'Y': list(range(0, 10)),
}

# ─────────────────────────────────────────────
# Constraint: all letters must be distinct AND
#             SEND + MORE == MONEY
# ─────────────────────────────────────────────

def check_solution(assignment):
    """Return True if the assignment satisfies all constraints."""
    # All-different
    vals = list(assignment.values())
    if len(vals) != len(set(vals)):
        return False

    S = assignment['S']
    E = assignment['E']
    N = assignment['N']
    D = assignment['D']
    M = assignment['M']
    O = assignment['O']
    R = assignment['R']
    Y = assignment['Y']

    SEND  = 1000*S + 100*E + 10*N + D
    MORE  = 1000*M + 100*O + 10*R + E
    MONEY = 10000*M + 1000*O + 100*N + 10*E + Y

    return SEND + MORE == MONEY

# ─────────────────────────────────────────────
# Backtracking Search (generate & test)
# With pruning: stop early if digits repeat
# ─────────────────────────────────────────────

def backtrack(assignment, variables, domains):
    if len(assignment) == len(variables):
        # Final check: arithmetic constraint
        if check_solution(assignment):
            return assignment
        return None

    var = variables[len(assignment)]   # assign in order

    for value in domains[var]:
        # All-different check (cheap early prune)
        if value in assignment.values():
            continue
        assignment[var] = value
        result = backtrack(assignment, variables, domains)
        if result:
            return result
        del assignment[var]

    return None

# ─────────────────────────────────────────────
# Solve
# ─────────────────────────────────────────────

print("=" * 50)
print("  Crypt-Analysis Puzzle – CSP Solution")
print("  (Fig 5.2a – SEND + MORE = MONEY)")
print("=" * 50)

print("\nPuzzle:")
print("    S E N D")
print("  + M O R E")
print("  ---------")
print("  M O N E Y")
print()
print("Each letter = a unique digit (0-9).")
print("S ≠ 0,  M ≠ 0  (no leading zeros)\n")

solution = backtrack({}, variables, domains)

if solution:
    S = solution['S']
    E = solution['E']
    N = solution['N']
    D = solution['D']
    M = solution['M']
    O = solution['O']
    R = solution['R']
    Y = solution['Y']

    SEND  = 1000*S + 100*E + 10*N + D
    MORE  = 1000*M + 100*O + 10*R + E
    MONEY = 10000*M + 1000*O + 100*N + 10*E + Y

    print("Solution found!\n")
    print("Letter → Digit mapping:")
    for letter in variables:
        print(f"  {letter}  →  {solution[letter]}")

    print(f"\nVerification:")
    print(f"  SEND  = {SEND}")
    print(f"  MORE  = {MORE}")
    print(f"  MONEY = {MONEY}")
    print(f"\n  {SEND} + {MORE} = {SEND + MORE}  →  ", end="")
    if SEND + MORE == MONEY:
        print(f"MONEY ({MONEY}) ✓")
    else:
        print("MISMATCH ✗")

    print("\nFormatted solution:")
    print(f"      {S} {E} {N} {D}   (SEND  = {SEND})")
    print(f"  +   {M} {O} {R} {E}   (MORE  = {MORE})")
    print(f"  ---------")
    print(f"  {M} {O} {N} {E} {Y}   (MONEY = {MONEY})")
else:
    print("No solution found.")

# ─────────────────────────────────────────────
# CSP Summary
# ─────────────────────────────────────────────
print("\nCSP Framework Summary:")
print(f"  Variables   : {variables}")
print(f"  Domain size : 10 digits each  (S,M start from 1)")
print(f"  Constraints : All-Different + SEND+MORE=MONEY")
print(f"  Algorithm   : Backtracking with early all-different pruning")
