# Requirements Checklist

## R1: Dataset Definition
- [x] Integer array of size N defined
- [x] IA8: N=8
- [x] IA10: N=10
- [x] IA50: N=50
- [x] IA100: N=100

## R2: Random Arrays
- [x] Randomly built
- [x] Both positive and negative integers
- [x] Uniformly distributed over interval centered at 0

## R3: Backtracking Solution
- [x] Implemented backtracking for SSP
- [x] Run on IA8 → SB-8
- [x] Run on IA10 → SB-10

## R4: Backtracking Timing
- [x] TB-8 measured
- [x] TB-10 measured
- [x] TB-10/TB-8 computed vs 10/8 = 1.25
- [x] Conclusion about feasibility on larger arrays

## R5: Neighborhood Search
- [x] Implemented neighborhood search
- [x] Run on IA8 → SNS-8
- [x] Run on IA10 → SNS-10
- [x] Run on IA50 → SNS-50
- [x] Run on IA100 → SNS-100
- [x] SNS-8 compared with SB-8
- [x] SNS-10 compared with SB-10

## R6: Neighborhood Search Timing
- [x] TNS-8 measured
- [x] TNS-10 measured
- [x] TNS-50 measured
- [x] TNS-100 measured
- [x] TNS-10/TNS-8 or TB-8/TNS-8 and TB-10/TNS-10 compared
- [x] Conclusion about feasibility on larger arrays

## R7: NS vs Backtracking Conclusion
- [x] Conclusions drawn from R4 and R5 results

## R8: Simulated Annealing
- [x] Implemented SA for SSP
- [x] Run on IA8, IA10, IA50, IA100
- [x] 3 different parameter sets
- [x] S[]SA-8, S[]SA-10, S[]SA-50, S[]SA-100 (each with 3 solutions)

## R9: Tabu Search
- [x] Implemented TS for SSP
- [x] Run 10 times on each array with different starting points
- [x] Best solution from 10 runs declared official
- [x] 3 different tabu tenures per array (scaled to N)
- [x] S[]TS-8, S[]TS-10, S[]TS-50, S[]TS-100 (each with 3 solutions)

## R10: Solution Comparison
- [x] S[]SA-i compared with S[]TS-i
- [x] Both compared with SNS-i
- [x] Both compared with SB-i
- [x] For i = 8, 10, 50, 100

## R11: SA and TS Timing
- [x] T[]SA-i measured (3 × 4 = 12 measurements)
- [x] T[]TS-i measured (3 × 4 = 12 measurements)
- [x] T[]SA-10/T[]SA-8 computed
- [x] T[]TS-10/T[]TS-8 computed
- [x] TB-8/T[]SA-8 compared
- [x] TB-10/T[]SA-10 compared
- [x] TB-8/T[]TS-8 compared
- [x] TB-10/T[]TS-10 compared
- [x] Conclusions about feasibility on larger arrays

## R12: Time vs Optimality Correlation
- [x] T[]SA-50 vs TNS-50
- [x] T[]SA-100 vs TNS-100
- [x] T[]TS-50 vs TNS-50
- [x] T[]TS-100 vs TNS-100
- [x] Correlated with optimality
- [x] Conclusions drawn

## R13: SA Parameter Influence
- [x] S[]SA-8 compared (3 elements)
- [x] S[]SA-10 compared (3 elements)
- [x] S[]SA-50 compared (3 elements)
- [x] S[]SA-100 compared (3 elements)
- [x] Conclusions about initial temperature, temperature length, cooling ratio influence

## R14: TS Tenure Influence
- [x] S[]TS-8 compared (3 elements)
- [x] S[]TS-10 compared (3 elements)
- [x] S[]TS-50 compared (3 elements)
- [x] S[]TS-100 compared (3 elements)
- [x] Conclusions about tabu tenure influence

## R15: SA/TS vs NS/BT Conclusions
- [x] Conclusions from R9-R14 about advantages/disadvantages

## R16: Intermediate Solution Tracking & Visualization
- [x] All intermediate solutions stored during each run
- [x] Best solutions stored
- [x] Graphic representation module implemented
- [x] Cost stored and represented (integer/float)

## R17: Article (6-10 pages)
- [x] Title: "A heuristic approach to solving the subset sum problem. Simulated annealing and tabu search"
- [x] Description of neighborhood search
- [x] Description of simulated annealing
- [x] Description of tabu search
- [x] Relevant graphics from runs
- [x] Conclusions from requirements R3, R4, R5, R6, R9, R10, R11, R12, R13, R14

## R18: Scientific Writing Style
- [x] Logical order
- [x] Heuristics as viable alternative to backtracking on large solution spaces
- [x] SSP as chosen problem
- [x] Comparison between BT, NS, SA, TS on running times and optimality
- [x] Major conclusions from mathematical facts or graphics, not intuition
