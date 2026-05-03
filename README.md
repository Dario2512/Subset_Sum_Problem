# Subset Sum Problem - Heuristic Methods Project

A comparative study of four algorithmic approaches for solving the Subset Sum Problem: backtracking, neighborhood search, simulated annealing, and tabu search.

## Project Overview

This project implements and compares exact and heuristic methods for the Subset Sum Problem (SSP): given a set of integers (both positive and negative), find a subset whose sum is as close to zero as possible.

### Algorithms Implemented

1. **Backtracking** - Exact algorithm with pruning (O(2^N) complexity)
2. **Neighborhood Search** - Hill climbing with bit-flip neighborhood
3. **Simulated Annealing** - Metaheuristic with probabilistic acceptance
4. **Tabu Search** - Memory-based metaheuristic with tabu list

## Project Structure

```
.
├── data_generator.py          # Generates random integer arrays
├── backtracking.py            # Backtracking implementation
├── neighborhood_search.py    # Neighborhood search implementation
├── simulated_annealing.py     # Simulated annealing implementation
├── tabu_search.py            # Tabu search implementation
├── visualization.py           # Plotting module for convergence curves
├── main.py                    # Main runner executing all experiments
├── datasets.json              # Generated integer arrays (IA8, IA10, IA50, IA100)
├── results.json               # Numerical results (machine-readable)
├── results_summary.txt       # Textual results summary
├── plots/                     # 34 PNG plots of algorithm runs
└── Article_HM.pdf             # Final scientific article (6-10 pages)
```

## Installation

### Requirements

- Python 3.7+
- Required packages:
  ```bash
  pip install matplotlib
  ```

### Setup

1. Clone or download the project
2. Install dependencies:
   ```bash
   pip install matplotlib
   ```

## Usage

### Run All Experiments

To run all algorithms and generate results:

```bash
python main.py
```

This will:
- Generate 4 random integer arrays (IA8, IA10, IA50, IA100)
- Run backtracking on IA8 and IA10
- Run neighborhood search on all 4 arrays
- Run simulated annealing on all 4 arrays (3 parameter sets each)
- Run tabu search on all 4 arrays (3 tenures, 10 runs each)
- Generate all plots in the `plots/` directory
- Save results to `results.json` and `results_summary.txt`

### Run Individual Algorithms

```bash
# Generate datasets
python data_generator.py

# Backtracking (only on small instances)
python backtracking.py

# Neighborhood search
python neighborhood_search.py

# Simulated annealing
python simulated_annealing.py

# Tabu search
python tabu_search.py
```

## Datasets

Four random integer arrays are generated with uniform distribution centered at zero:

| Dataset | Size (N) | Range | Description |
|---------|----------|-------|-------------|
| IA8     | 8        | [-50, 50] | Small instance for backtracking |
| IA10    | 10       | [-50, 50] | Small instance for backtracking |
| IA50    | 50       | [-100, 100] | Medium instance |
| IA100   | 100      | [-100, 100] | Large instance |

## Results Summary

### Solution Quality

| Algorithm | IA8 | IA10 | IA50 | IA100 |
|-----------|-----|------|------|-------|
| Backtracking | 0 | 0 | - | - |
| Neighborhood Search | 6 | 2 | 0 | 1 |
| Simulated Annealing | 0 | 0 | 0 | 0 |
| Tabu Search | 1 | 0 | 0 | 0 |

### Key Findings

- **Backtracking**: Exponential complexity confirmed (TB-10/TB-8 = 2.02 vs linear 1.25)
- **Neighborhood Search**: Fast but gets stuck in local optima on small instances
- **Simulated Annealing**: Found optimal solutions on all instances, robust to parameter choices
- **Tabu Search**: Found optimal solutions on all except one configuration (IA8, tenure 0)

### Execution Times

| Algorithm | IA8 | IA10 | IA50 | IA100 |
|-----------|-----|------|------|-------|
| Backtracking | 0.000073s | 0.000148s | - | - |
| Neighborhood Search | 0.000017s | 0.000021s | 0.000111s | 0.000427s |
| Simulated Annealing | ~0.05s | ~0.05s | ~0.12s | ~0.21s |
| Tabu Search | ~0.05s | ~0.06s | ~0.7s | ~1.9s |

## Plots

The `plots/` directory contains 34 PNG files:

- **Individual algorithm plots**: Convergence curves for each algorithm on each dataset
- **Comparison plots**: Side-by-side comparison of all algorithms on each dataset
- **Parameter sensitivity plots**: SA parameter sets and TS tenures

Key comparison plots:
- `plots/comparison_IA8.png` - All algorithms on IA8
- `plots/comparison_IA10.png` - All algorithms on IA10
- `plots/comparison_IA50.png` - NS, SA, TS on IA50
- `plots/comparison_IA100.png` - NS, SA, TS on IA100

## Article

The scientific article "A heuristic approach to solving the subset sum problem. Simulated annealing and tabu search" is available as `Article_HM.pdf`.

### Article Contents

- Introduction to heuristic methods and SSP
- Problem statement and dataset description
- Detailed description of each algorithm
- Experimental results and analysis
- Comparative analysis of solution quality and execution time
- Conclusions and recommendations

## Algorithm Parameters

### Simulated Annealing

Three parameter sets tested:

| Set | Initial Temp | Temp Length | Cooling Ratio |
|-----|--------------|-------------|---------------|
| 0   | 1500         | 500         | 0.9           |
| 1   | 15000        | 1500        | 0.99          |
| 2   | 5000         | 1000        | 0.95          |

### Tabu Search

Tabu tenures scaled to problem size:

| Dataset | N  | Tenure 0 | Tenure 1 | Tenure 2 |
|---------|----|----------|----------|----------|
| IA8     | 8  | 2        | 3        | 4        |
| IA10    | 10 | 3        | 4        | 5        |
| IA50    | 50 | 10       | 15       | 20       |
| IA100   | 100| 20       | 30       | 40       |

## Requirements Fulfilled

All 18 project requirements have been completed:

1. ✅ Dataset definition (4 integer arrays)
2. ✅ Random array generation with uniform distribution
3. ✅ Backtracking implementation and execution
4. ✅ Backtracking timing and complexity analysis
5. ✅ Neighborhood search implementation and execution
6. ✅ Neighborhood search timing and analysis
7. ✅ NS vs backtracking comparison
8. ✅ Simulated annealing with 3 parameter sets
9. ✅ Tabu search with 3 tenures and 10 runs
10. ✅ Solution comparison across all algorithms
11. ✅ SA and TS timing analysis
12. ✅ Time vs optimality correlation
13. ✅ SA parameter influence analysis
14. ✅ TS tenure influence analysis
15. ✅ Overall conclusions
16. ✅ Intermediate solution tracking and visualization
17. ✅ Scientific article (6-10 pages)
18. ✅ Scientific writing style

## Citation

If you use this project, please cite the article:

```
A heuristic approach to solving the subset sum problem. 
Simulated annealing and tabu search
```

## License

This project was created for the Heuristic Methods course.
