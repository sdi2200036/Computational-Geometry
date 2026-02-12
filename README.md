# Computational Geometry Project

This project collects four implementations for a Computational Geometry assignment (A-D) and summarizes the experimental results recorded in `results.txt`.

## Overview

- **Part A: Convex Hull (2D & 3D)**
  - Algorithms: Incremental, Gift Wrapping (Jarvis), Divide & Conquer, QuickHull.
  - 2D correctness: On 200 random points all methods produced the same hull size (16 vertices), which is expected for non-degenerate input.
  - 3D hull: Uses QuickHull (via SciPy) on 180 points in $\mathbb{R}^3$; visualization saved to `convex_hull_3d.png`.

- **Part B: Linear Programming**
  - Solves $\max\{-5x_1 + 12x_2\}$ under given constraints using `scipy.linprog` (HiGHS).

- **Part C: Delaunay Triangulation (Lifting Method)**
  - Lifts $(x,y) \to (x,y,x^2+y^2)$, computes 3D convex hull, and keeps lower faces (normal $z<0$) to form the Delaunay triangulation.

- **Part D: KD-tree & Orthogonal Range Search**
  - Builds a balanced KD-tree via median splits, then performs rectangular range queries with visualization.

## Results (from `results.txt`)

### Part A: Convex Hull (2D)

**Correctness on 200 random points**
- Hull vertices: Incremental = 16, Gift = 16, QuickHull = 16, D&C = 16.
- Observation: All sets match; discrepancies are only possible with collinear points or rounding.

**Execution times (seconds)**

| N     | Incremental | Gift Wrapping | QuickHull | Divide & Conquer |
|-------|-------------|---------------|-----------|------------------|
| 200   | 0.00132     | 0.01324       | 0.00216   | 0.00661          |
| 1000  | 0.00727     | 0.07084       | 0.00897   | 0.02641          |
| 5000  | 0.03661     | 0.54639       | 0.04646   | 0.14289          |
| 10000 | 0.06688     | 1.01738       | 0.08879   | 0.29824          |

**Behavior summary**
- Incremental ($O(n \log n)$): Fastest in tests; stable after sorting.
- QuickHull (average $O(n \log n)$): Close to incremental; slightly slower due to recursion. Worst case $O(n^2)$ not observed.
- Divide & Conquer: Correct but slower; merge step (incremental) adds overhead.
- Gift Wrapping ($O(n\cdot h)$): Slow for large $n$; practical only for small sets or small $h$.

**Visualization**
- `convex_hull_2d.png` shows the hull of 200 points using the incremental method.

### Part A: Convex Hull (3D)
- Uses `scipy.spatial.ConvexHull` (QuickHull 3D) on 180 points.
- Output: number of hull vertices and faces reported by SciPy.
- Visualization: `convex_hull_3d.png`.

### Part B: Linear Programming
- `scipy.linprog` (HiGHS) solves the minimization form of the objective.
- Optimal solution: $(x_1, x_2) = (18.14285714, 6.14285714)$.
- Maximum value of $-5x_1 + 12x_2$ is $-17.0$.

### Part C: Delaunay Triangulation
- Lifting method with 3D hull; lower faces define the triangulation.
- Visualizations:
  - `delaunay_steps.png` (step-by-step with 10 points)
  - `delaunay_final.png` (final triangulation with 50 points)

### Part D: KD-tree & Range Search
- KD-tree construction in $O(n \log n)$ using median splits.
- Visualizations:
  - `D2_visuals.png` (space partition + tree structure)
  - `D4_search_results.png` (range search on 200 points)

## Files

- `part_a.py` - Convex hull algorithms (2D & 3D) and visualizations.
- `part_b.py` - Linear programming solution.
- `part_c.py` - Delaunay triangulation via lifting.
- `part_d.py` - KD-tree and orthogonal range search.
- `results.txt` - Recorded results and commentary.

## Requirements

The scripts rely on common scientific Python libraries:
- `numpy`
- `scipy`
- `matplotlib`

## How to Run

Run each part from the project root:

```bash
python part_a.py
python part_b.py
python part_c.py
python part_d.py
```

Outputs (plots) are saved to image files as noted above.
