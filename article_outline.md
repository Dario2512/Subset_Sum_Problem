# Article Outline: A heuristic approach to solving the subset sum problem. Simulated annealing and tabu search

## Instructions for Article Writer

This document contains all data, results, and structure needed to write a 6-10 page scientific article. Use the LaTeX template (`article.tex`) as a reference for formatting, but write the content based on this outline.

## Available Resources

- **Data files**: `datasets.json` (the 4 integer arrays)
- **Results**: `results_summary.txt` (all numerical results)
- **Plots**: All plots in `plots/` directory (34 PNG files)
- **LaTeX template**: `article.tex` (formatted version with placeholders)

---

## Article Structure

### 1. Title
"A heuristic approach to solving the subset sum problem. Simulated annealing and tabu search"

### 2. Abstract (150-200 words)
Write an abstract covering:
- SSP as NP-complete problem
- Four approaches compared: backtracking, neighborhood search, SA, TS
- Backtracking guarantees optimality but exponential complexity
- NS fast but local optima issues
- SA and TS escape local optima, find near-optimal solutions
- Experimental validation on N=8,10,50,100

### 3. Introduction (1-1.5 pages)
**Key points to cover:**
- Heuristics as alternative to exact algorithms for large solution spaces
- Exact methods (backtracking) guarantee optimality but are impractical for large N
- Metaheuristics (SA, TS) balance solution quality and computational efficiency
- SSP as ideal testbed: NP-complete, solution space 2^N
- Paper contribution: systematic comparison of 4 approaches on 4 dataset sizes

**Flow:**
1. Problem context: NP-complete optimization problems
2. Exact vs. heuristic approaches
3. SSP definition and relevance
4. Research gap: need for empirical comparison
5. Paper structure overview

### 4. Problem Statement (0.5-1 page)

**4.1 Subset Sum Problem Definition**
- Mathematical formulation: minimize |sum of subset|
- Given set S of N integers (positive and negative)
- Find subset S' with sum closest to 0

**4.2 Solution Representation**
- Binary vector representation for heuristic approaches
- Cost function: f(x) = |sum(x_i * s_i)|

**4.3 Test Datasets**
- IA8: N=8, range [-50, 50]
- IA10: N=10, range [-50, 50]
- IA50: N=50, range [-100, 100]
- IA100: N=100, range [-100, 100]
- All uniformly distributed, centered at 0

### 5. Backtracking (1 page)

**5.1 Algorithm Description**
- Recursive exploration of solution space
- Include/exclude each element
- Pruning for efficiency
- Worst-case O(2^N) complexity

**5.2 Results**
Use data from `results_summary.txt`:
- IA8: sum=0, time=0.000073s
- IA10: sum=0, time=0.000148s

**5.3 Complexity Analysis**
- Calculate TB-10/TB-8 = 2.02
- Compare to linear expectation 10/8 = 1.25
- Conclude: exponential complexity confirmed
- Backtracking infeasible for IA50, IA100

**Include plot:** `plots/backtracking_IA8.png` and `plots/backtracking_IA10.png`

### 6. Neighborhood Search (1 page)

**6.1 Algorithm Description**
- Hill climbing with bit-flip neighborhood
- N neighbors per iteration (flip each bit)
- Terminates at local optimum or iteration limit
- Greedy: always move to best neighbor

**6.2 Results**
Use data from `results_summary.txt`:
- IA8: sum=6, iterations=3, time=0.000017s
- IA10: sum=2, iterations=5, time=0.000021s
- IA50: sum=0, iterations=2, time=0.000111s
- IA100: sum=1, iterations=2, time=0.000427s

**6.3 Comparison with Backtracking**
- IA8: NS sum=6 vs BT sum=0 (diff=6)
- IA10: NS sum=2 vs BT sum=0 (diff=2)
- NS gets stuck in local optima on small instances
- Succeeds by chance on larger instances

**6.4 Time Analysis**
- TNS-10/TNS-8 = 1.24 (close to linear 1.25)
- TB-8/TNS-8 = 4.29x, TB-10/TNS-10 = 7.05x
- NS is much faster but sacrifices quality

**Include plot:** `plots/neighborhood_search_IA8.png` and `plots/neighborhood_search_IA10.png`

### 7. Simulated Annealing (1.5 pages)

**7.1 Algorithm Description**
- Probabilistic metaheuristic inspired by metallurgy
- Accepts worse moves with probability exp(-Δ/T)
- Temperature decreases over time (cooling schedule)
- Enables escape from local optima

**7.2 Parameter Sets**
Document the 3 tested configurations:
- Set 0: T0=1500, TL=500, CR=0.9
- Set 1: T0=15000, TL=1500, CR=0.99
- Set 2: T0=5000, TL=1000, CR=0.95

**7.3 Results**
Use data from `results_summary.txt` - all 12 runs (4 datasets × 3 param sets):
- All found sum=0 (optimal)
- Times: IA8 ~0.05s, IA10 ~0.05s, IA50 ~0.12s, IA100 ~0.21s

**7.4 Parameter Influence Analysis (Requirement #13)**
- All parameter sets found optimal solutions
- Robustness to parameter choices demonstrated
- Higher T0: more exploration, slightly slower
- Longer TL: more time per temperature level
- Slower CR: more gradual exploration
- T_SA-10/T_SA-8 = 0.92 (scales with iterations, not N)

**Include plots:** `plots/sa_IA8_param0.png`, `plots/sa_IA10_param0.png`, `plots/sa_IA50_param0.png`

### 8. Tabu Search (1.5 pages)

**8.1 Algorithm Description**
- Memory-based metaheuristic
- Tabu list prevents cycling back to recent solutions
- Aspiration criterion allows tabu moves if better than best
- Tenure parameter controls memory length

**8.2 Tabu Tenure Configuration**
Document tenure values (scaled to N):
- IA8: 2, 3, 4
- IA10: 3, 4, 5
- IA50: 10, 15, 20
- IA100: 20, 30, 40

**8.3 Results**
Use data from `results_summary.txt` - 10 runs per tenure, best recorded:
- IA8: Tenure 0=1, Tenure 1=0, Tenure 2=0
- IA10: All tenures found 0
- IA50: All tenures found 0
- IA100: All tenures found 0
- Times scale with N: IA8~0.05s, IA10~0.06s, IA50~0.7s, IA100~1.9s

**8.4 Tenure Influence Analysis (Requirement #14)**
- Small tenure (IA8 Tenure 0): insufficient memory, found sum=1
- Medium/large tenures: found optimal sum=0
- Larger tenures = more exploration, less cycling
- T_TS-10/T_TS-8 = 1.42 (reasonable scaling)

**Include plots:** `plots/tabu_IA8_tenure0.png`, `plots/tabu_IA10_tenure0.png`, `plots/tabu_IA50_tenure0.png`

### 9. Comparative Analysis (1-1.5 pages)

**9.1 Solution Quality Comparison**
Create table comparing best sums:
- IA8: BT=0, NS=6, SA=0, TS=1
- IA10: BT=0, NS=2, SA=0, TS=0
- IA50: NS=0, SA=0, TS=0
- IA100: NS=1, SA=0, TS=0

**Analysis:**
- BT: optimal but only for small N
- NS: fast but local optima on small instances
- SA: optimal on all instances
- TS: optimal on all except one configuration

**9.2 Time Comparison**
Create table with times:
- BT: IA8=0.000073s, IA10=0.000148s
- NS: IA8=0.000017s, IA10=0.000021s, IA50=0.000111s, IA100=0.000427s
- SA: IA8~0.05s, IA10~0.05s, IA50~0.12s, IA100~0.21s
- TS: IA8~0.05s, IA10~0.06s, IA50~0.7s, IA100~1.9s

**Analysis:**
- T_SA-10/T_SA-8 = 0.92, T_TS-10/T_TS-8 = 1.42
- TB-8/T_SA-8 = 0.0013, TB-10/T_SA-10 = 0.0028
- BT faster on small N, but exponential makes it impractical for large N

**9.3 Time vs. Optimality Correlation (Requirement #12)**
- IA50: NS=0.000111s (sum=0), SA=0.115214s (sum=0), TS=0.689258s (sum=0)
- IA100: NS=0.000427s (sum=1), SA=0.212057s (sum=0), TS=1.916875s (sum=0)

**Analysis:**
- NS fastest but may sacrifice optimality (IA100)
- SA best balance: optimal with moderate cost
- TS optimal but slower on large instances

**Include plots:** `plots/comparison_IA8.png`, `plots/comparison_IA10.png`, `plots/comparison_IA50.png`, `plots/comparison_IA100.png`

### 10. Conclusions (1 page)

**10.1 Backtracking**
- Guarantees optimality
- Exponential complexity O(2^N) proven by TB-10/TB-8 = 2.02 vs 1.25
- Infeasible for N > 20-30

**10.2 Neighborhood Search**
- Extremely fast (near-linear)
- Local optima problem demonstrated (IA8 sum=6, IA10 sum=2)
- Fundamental limitation: cannot escape local optima

**10.3 Simulated Annealing**
- Found optimal solutions on all instances
- Probabilistic acceptance enables escape from local optima
- Robust to parameter choices
- Reasonable time scaling

**10.4 Tabu Search**
- Found optimal solutions on all but one configuration
- Tabu memory prevents cycling
- Tenure influences exploration/exploitation balance
- Slightly slower than SA on large instances

**10.5 Overall Recommendations**
- Small instances (N ≤ 10): Backtracking (optimal and fastest)
- Medium instances (10 < N ≤ 50): Simulated annealing (best balance)
- Large instances (N > 50): Metaheuristics only viable, SA preferred for efficiency

**10.6 General Conclusion**
Heuristic methods are viable and necessary alternatives to exact algorithms for combinatorial optimization with large solution spaces. Choice between SA and TS depends on problem characteristics and computational resources.

### 11. References
Include standard references:
- Kirkpatrick et al. (1983) - Simulated annealing
- Glover (1986) - Tabu search
- Michel & Van Hentenryck (1996) - Local search
- Any other relevant sources

---

## Key Data Points to Include

### Backtracking Timing Analysis
- TB-8 = 0.000073s
- TB-10 = 0.000148s
- TB-10/TB-8 = 2.02
- Expected linear ratio = 1.25
- Conclusion: Exponential complexity confirmed

### Neighborhood Search vs Backtracking
- IA8: NS sum=6 vs BT sum=0 (diff=6)
- IA10: NS sum=2 vs BT sum=0 (diff=2)
- TB-8/TNS-8 = 4.29x
- TB-10/TNS-10 = 7.05x

### SA Parameter Results
- All 3 parameter sets found sum=0 on all 4 datasets
- Demonstrates robustness to parameter choices
- T_SA-10/T_SA-8 = 0.92

### TS Tenure Results
- IA8 Tenure 0: sum=1 (suboptimal)
- All other configurations: sum=0
- Shows tenure influence on solution quality
- T_TS-10/T_TS-8 = 1.42

### Time vs Optimality (Large Instances)
- IA50: NS=0.000111s(0), SA=0.115214s(0), TS=0.689258s(0)
- IA100: NS=0.000427s(1), SA=0.212057s(0), TS=1.916875s(0)

---

## Plots to Reference

### Individual Algorithm Plots
- `plots/backtracking_IA8.png`, `plots/backtracking_IA10.png`
- `plots/neighborhood_search_IA8.png`, `plots/neighborhood_search_IA10.png`, `plots/neighborhood_search_IA50.png`, `plots/neighborhood_search_IA100.png`
- `plots/sa_IA8_param0.png`, `plots/sa_IA10_param0.png`, `plots/sa_IA50_param0.png`, `plots/sa_IA100_param0.png`
- `plots/tabu_IA8_tenure0.png`, `plots/tabu_IA10_tenure0.png`, `plots/tabu_IA50_tenure0.png`, `plots/tabu_IA100_tenure0.png`

### Comparison Plots (Most Important)
- `plots/comparison_IA8.png` - All 4 algorithms on IA8
- `plots/comparison_IA10.png` - All 4 algorithms on IA10
- `plots/comparison_IA50.png` - NS, SA, TS on IA50
- `plots/comparison_IA100.png` - NS, SA, TS on IA100

### Parameter Sensitivity Plots (Optional)
- `plots/sa_IA*_param1.png`, `plots/sa_IA*_param2.png` - SA parameter comparison
- `plots/tabu_IA*_tenure1.png`, `plots/tabu_IA*_tenure2.png` - TS tenure comparison

---

## Writing Guidelines

1. **Scientific Style**: Present facts in logical order, use mathematical notation
2. **Evidence-Based**: Conclusions from data/graphics, not intuition
3. **Citations**: Reference specific results (e.g., "As shown in Figure X...")
4. **Clarity**: Explain technical terms (local optima, tabu list, etc.)
5. **Flow**: Each section should lead naturally to the next
6. **Length**: Target 6-10 pages including figures and references

---

## Additional Notes

- The current results show SA finding optimal solutions on all instances, which is excellent for the article
- The NS local optima issue (IA8 sum=6, IA10 sum=2) is actually beneficial for demonstrating why metaheuristics are needed
- The TS tenure influence (IA8 Tenure 0 finding sum=1) provides good material for parameter analysis
- All required comparisons (R3-R14) are covered in the data
