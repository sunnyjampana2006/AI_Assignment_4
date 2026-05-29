# CSP Programming Assignment

Constraint Satisfaction Problem (CSP) implementations in Python.

---

## Tasks

### Task 1 – Australia Map Coloring
**File:** `task1_australia_map_coloring.py`

Colors the 7 principal states/territories of Australia (WA, NT, SA, Queensland, NSW, V, T) using CSP backtracking so that no two adjacent regions share a color.

- **Variables:** 7 regions  
- **Domain:** {Red, Green, Blue}  
- **Constraints:** Adjacent regions must have different colors  
- **Algorithm:** Backtracking Search

```
Run:  python task1_australia_map_coloring.py
```

---

### Task 2 – Telangana Districts Map Coloring
**File:** `task2_telangana_map_coloring.py`

Applies map coloring CSP to all 33 districts of Telangana using 4 colors (guaranteed sufficient by the Four Color Theorem).

- **Variables:** 33 districts  
- **Domain:** {Crimson, SteelBlue, SeaGreen, Orange}  
- **Constraints:** Adjacent districts must have different colors  
- **Algorithm:** Backtracking + MRV heuristic + Forward Checking  
- **Output:** Console solution + `telangana_map_coloring.png` visualization

```
Run:  python task2_telangana_map_coloring.py
```

---

### Task 3 – Sudoku Puzzle
**File:** `task3_sudoku_csp.py`

Solves a standard 9×9 Sudoku puzzle using CSP techniques.

- **Variables:** 81 cells  
- **Domain:** {1–9} per empty cell  
- **Constraints:** All-different in each row, column, and 3×3 box  
- **Algorithm:** AC-3 Arc Consistency + Backtracking + MRV + Forward Checking

```
Run:  python task3_sudoku_csp.py
```

---

### Task 4 – Crypt-Analysis Puzzle (SEND + MORE = MONEY)
**File:** `task4_cryptanalysis_csp.py`

Solves the classic cryptarithmetic puzzle from Fig 5.2a (Russell & Norvig, AIMA):

```
    S E N D
  + M O R E
  ---------
  M O N E Y
```

Each letter maps to a unique digit; S and M are non-zero.

- **Variables:** {S, E, N, D, M, O, R, Y}  
- **Domain:** 0–9 (S,M: 1–9)  
- **Constraints:** All-different + arithmetic equality  
- **Algorithm:** Backtracking with all-different pruning

```
Run:  python task4_cryptanalysis_csp.py
```

---

## Requirements

```
python 3.x
matplotlib   # only needed for the Task 2 visualization
```

Install matplotlib:
```
pip install matplotlib
```
