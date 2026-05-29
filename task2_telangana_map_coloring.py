# Task 2: Map Coloring Problem – 33 Districts of Telangana
# Uses CSP with backtracking + visualisation via matplotlib

# ─────────────────────────────────────────────
# Adjacency list (borders) for all 33 districts
# ─────────────────────────────────────────────

neighbors = {
    'Adilabad':              ['Kumurambheem Asifabad', 'Nirmal', 'Mancherial'],
    'Kumurambheem Asifabad': ['Adilabad', 'Mancherial'],
    'Mancherial':            ['Kumurambheem Asifabad', 'Adilabad', 'Nirmal',
                              'Jagtial', 'Peddapalli', 'Jayashankar Bhupalpally'],
    'Nirmal':                ['Adilabad', 'Mancherial', 'Nizamabad', 'Jagtial',
                              'Kamareddy'],
    'Nizamabad':             ['Nirmal', 'Kamareddy', 'Jagtial'],
    'Jagtial':               ['Nirmal', 'Nizamabad', 'Mancherial', 'Peddapalli',
                              'Karimnagar', 'Rajanna Sircilla', 'Kamareddy'],
    'Kamareddy':             ['Nizamabad', 'Nirmal', 'Jagtial',
                              'Rajanna Sircilla', 'Medak', 'Sangareddy'],
    'Rajanna Sircilla':      ['Jagtial', 'Kamareddy', 'Karimnagar',
                              'Siddipet', 'Medak'],
    'Karimnagar':            ['Jagtial', 'Rajanna Sircilla', 'Peddapalli',
                              'Jayashankar Bhupalpally', 'Siddipet',
                              'Yadadri Bhuvanagiri'],
    'Peddapalli':            ['Mancherial', 'Jagtial', 'Karimnagar',
                              'Jayashankar Bhupalpally'],
    'Jayashankar Bhupalpally': ['Peddapalli', 'Mancherial', 'Karimnagar',
                                'Mulugu', 'Bhadradri Kothagudem',
                                'Mahabubabad', 'Jangaon',
                                'Yadadri Bhuvanagiri'],
    'Mulugu':                ['Jayashankar Bhupalpally', 'Bhadradri Kothagudem'],
    'Bhadradri Kothagudem':  ['Mulugu', 'Jayashankar Bhupalpally',
                              'Mahabubabad', 'Khammam'],
    'Siddipet':              ['Rajanna Sircilla', 'Karimnagar', 'Medak',
                              'Medchal Malkajgiri', 'Yadadri Bhuvanagiri',
                              'Jangaon'],
    'Medak':                 ['Kamareddy', 'Rajanna Sircilla', 'Siddipet',
                              'Sangareddy', 'Medchal Malkajgiri'],
    'Sangareddy':            ['Kamareddy', 'Medak', 'Medchal Malkajgiri',
                              'Vikarabad', 'Hyderabad'],
    'Medchal Malkajgiri':    ['Medak', 'Siddipet', 'Sangareddy',
                              'Hyderabad', 'Yadadri Bhuvanagiri'],
    'Hyderabad':             ['Sangareddy', 'Medchal Malkajgiri',
                              'Rangareddy'],
    'Yadadri Bhuvanagiri':   ['Karimnagar', 'Jayashankar Bhupalpally',
                              'Siddipet', 'Medchal Malkajgiri',
                              'Jangaon', 'Suryapet', 'Nalgonda',
                              'Rangareddy'],
    'Jangaon':               ['Karimnagar', 'Jayashankar Bhupalpally',
                              'Siddipet', 'Yadadri Bhuvanagiri',
                              'Mahabubabad', 'Suryapet'],
    'Mahabubabad':           ['Jayashankar Bhupalpally',
                              'Bhadradri Kothagudem', 'Jangaon',
                              'Suryapet', 'Khammam'],
    'Khammam':               ['Bhadradri Kothagudem', 'Mahabubabad',
                              'Suryapet', 'Nalgonda'],
    'Suryapet':              ['Jangaon', 'Mahabubabad', 'Khammam',
                              'Nalgonda', 'Yadadri Bhuvanagiri'],
    'Nalgonda':              ['Yadadri Bhuvanagiri', 'Suryapet', 'Khammam',
                              'Rangareddy', 'Mahabubnagar'],
    'Rangareddy':            ['Hyderabad', 'Sangareddy', 'Vikarabad',
                              'Mahabubnagar', 'Nalgonda',
                              'Yadadri Bhuvanagiri'],
    'Vikarabad':             ['Sangareddy', 'Rangareddy', 'Mahabubnagar'],
    'Mahabubnagar':          ['Vikarabad', 'Rangareddy', 'Nalgonda',
                              'Nagarkurnool', 'Wanaparthy',
                              'Jogulamba Gadwal'],
    'Nagarkurnool':          ['Mahabubnagar', 'Wanaparthy',
                              'Jogulamba Gadwal'],
    'Wanaparthy':            ['Mahabubnagar', 'Nagarkurnool',
                              'Jogulamba Gadwal'],
    'Jogulamba Gadwal':      ['Mahabubnagar', 'Nagarkurnool', 'Wanaparthy'],
    # Smaller / urban districts (treated as enclaves / simple adjacency)
    'Hanamkonda':            ['Jangaon', 'Mahabubabad'],
    'Warangal':              ['Jangaon', 'Hanamkonda'],
    'Hanumakonda':           ['Warangal', 'Jangaon'],
}

# Ensure symmetry
for dist, adj in list(neighbors.items()):
    for other in adj:
        if other in neighbors and dist not in neighbors[other]:
            neighbors[other].append(dist)

variables = list(neighbors.keys())

# 4 colours is enough for any planar map (four-colour theorem)
colors = ['Crimson', 'SteelBlue', 'SeaGreen', 'Orange']
domains = {v: list(colors) for v in variables}

# ─────────────────────────────────────────────
# Helper: select unassigned variable with
# Minimum Remaining Values (MRV) heuristic
# ─────────────────────────────────────────────

def select_unassigned_variable(assignment, domains):
    unassigned = [v for v in variables if v not in assignment]
    # MRV: pick variable with fewest legal values
    return min(unassigned, key=lambda v: len(domains[v]))

def is_consistent(var, value, assignment):
    for nb in neighbors.get(var, []):
        if nb in assignment and assignment[nb] == value:
            return False
    return True

def forward_checking(var, value, assignment, domains):
    """Remove value from neighbors' domains; return False if any domain empties."""
    pruned = {}
    for nb in neighbors.get(var, []):
        if nb not in assignment and value in domains[nb]:
            domains[nb].remove(value)
            pruned.setdefault(nb, []).append(value)
            if not domains[nb]:
                # Restore before returning failure
                for v, vals in pruned.items():
                    domains[v].extend(vals)
                return False, {}
    return True, pruned

def restore_domains(pruned, domains):
    for var, vals in pruned.items():
        domains[var].extend(vals)

def backtrack(assignment, domains):
    if len(assignment) == len(variables):
        return assignment
    var = select_unassigned_variable(assignment, domains)
    for value in list(domains[var]):
        if is_consistent(var, value, assignment):
            assignment[var] = value
            ok, pruned = forward_checking(var, value, assignment, domains)
            if ok:
                result = backtrack(assignment, domains)
                if result is not None:
                    return result
            restore_domains(pruned, domains)
            del assignment[var]
    return None

# ─────────────────────────────────────────────
# Solve
# ─────────────────────────────────────────────

print("=" * 55)
print("  Telangana Districts Map Coloring – CSP Solution")
print("=" * 55)

solution = backtrack({}, domains)

if solution:
    print(f"\nSolution found using {len(set(solution.values()))} colours!\n")
    for dist in variables:
        print(f"  {dist:<35} →  {solution[dist]}")

    print("\nVerification:")
    conflicts = 0
    for dist in variables:
        for nb in neighbors.get(dist, []):
            if nb in solution and solution[dist] == solution[nb]:
                print(f"  CONFLICT: {dist} vs {nb}")
                conflicts += 1
    if conflicts == 0:
        print("  All constraints satisfied! ✓")
else:
    print("No solution found.")

# ─────────────────────────────────────────────
# Visualisation (requires matplotlib)
# ─────────────────────────────────────────────

try:
    import matplotlib.pyplot as plt
    import matplotlib.patches as mpatches

    color_map = {
        'Crimson':  '#DC143C',
        'SteelBlue':'#4682B4',
        'SeaGreen': '#2E8B57',
        'Orange':   '#FF8C00',
    }

    fig, ax = plt.subplots(figsize=(14, 10))
    ax.set_facecolor('#1a1a2e')
    fig.patch.set_facecolor('#1a1a2e')

    # Simple grid layout – positions are approximate for visual clarity
    positions = {
        'Adilabad':               (5.5, 9.5),
        'Kumurambheem Asifabad':  (7.0, 9.5),
        'Mancherial':             (7.5, 8.5),
        'Nirmal':                 (5.0, 8.5),
        'Nizamabad':              (3.5, 8.0),
        'Jagtial':                (6.0, 7.5),
        'Kamareddy':              (4.0, 7.0),
        'Rajanna Sircilla':       (5.5, 6.8),
        'Karimnagar':             (6.8, 6.8),
        'Peddapalli':             (7.5, 7.2),
        'Jayashankar Bhupalpally':(8.5, 6.5),
        'Mulugu':                 (9.5, 6.5),
        'Bhadradri Kothagudem':   (9.8, 5.5),
        'Siddipet':               (5.8, 6.0),
        'Medak':                  (4.5, 6.0),
        'Sangareddy':             (3.5, 5.5),
        'Medchal Malkajgiri':     (5.0, 5.3),
        'Hyderabad':              (4.5, 4.8),
        'Yadadri Bhuvanagiri':    (6.5, 5.0),
        'Jangaon':                (7.2, 5.5),
        'Mahabubabad':            (8.2, 5.0),
        'Khammam':                (9.0, 4.5),
        'Suryapet':               (7.5, 4.3),
        'Nalgonda':               (6.5, 4.0),
        'Rangareddy':             (5.0, 4.0),
        'Vikarabad':              (3.5, 4.0),
        'Mahabubnagar':           (4.5, 3.2),
        'Nagarkurnool':           (5.2, 2.5),
        'Wanaparthy':             (5.8, 2.0),
        'Jogulamba Gadwal':       (5.0, 1.5),
        'Hanamkonda':             (7.8, 6.0),
        'Warangal':               (7.5, 6.5),
        'Hanumakonda':            (8.0, 6.8),
    }

    # Draw edges
    drawn = set()
    for dist, adjs in neighbors.items():
        if dist not in positions:
            continue
        x1, y1 = positions[dist]
        for nb in adjs:
            if nb not in positions:
                continue
            edge = tuple(sorted([dist, nb]))
            if edge not in drawn:
                x2, y2 = positions[nb]
                ax.plot([x1, x2], [y1, y2], color='white', lw=0.6, alpha=0.25, zorder=1)
                drawn.add(edge)

    # Draw nodes
    for dist, (x, y) in positions.items():
        c = color_map[solution.get(dist, 'SteelBlue')]
        ax.scatter(x, y, s=700, color=c, edgecolors='white', linewidths=1.2,
                   zorder=3, alpha=0.95)
        short = dist.split()[0]          # first word to keep label short
        ax.text(x, y - 0.45, short, ha='center', va='top',
                fontsize=6.5, color='white', fontweight='bold', zorder=4)

    # Legend
    patches = [mpatches.Patch(color=color_map[c], label=c) for c in colors]
    ax.legend(handles=patches, loc='lower right', fontsize=9,
              facecolor='#2d2d44', edgecolor='white', labelcolor='white')

    ax.set_title('Telangana Districts – CSP Map Colouring\n'
                 '(node colour = assigned colour; edges = shared borders)',
                 color='white', fontsize=13, pad=15)
    ax.axis('off')
    plt.tight_layout()
    plt.savefig('telangana_map_coloring.png', dpi=150,
                bbox_inches='tight', facecolor=fig.get_facecolor())
    plt.show()
    print("\nMap saved as 'telangana_map_coloring.png'")

except ImportError:
    print("\n[matplotlib not installed – skipping visualisation]")
    print("Install with:  pip install matplotlib")
