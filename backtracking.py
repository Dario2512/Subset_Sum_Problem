"""
Backtracking solution for the Subset Sum Problem.
Finds the optimal solution by exploring all possible subsets.
"""
import time


class BacktrackingSSP:
    def __init__(self, integers):
        self.integers = integers
        self.n = len(integers)
        self.best_sum = float('inf')
        self.best_subset = []
        self.intermediate_solutions = []  # For visualization

    def solve(self):
        """
        Solve SSP using backtracking with pruning.
        Returns: (best_subset, best_sum, time_taken, intermediate_solutions)
        """
        start_time = time.perf_counter()
        self.best_sum = float('inf')
        self.best_subset = []
        self.intermediate_solutions = []

        # Sort by absolute value to improve pruning effectiveness
        indexed_integers = [(abs(x), x) for x in self.integers]
        indexed_integers.sort(reverse=True)
        self.sorted_integers = [x for _, x in indexed_integers]

        # Calculate total sum for bounding
        self.total_sum = sum(abs(x) for x in self.sorted_integers)

        self._backtrack(0, [], 0)

        end_time = time.perf_counter()
        time_taken = end_time - start_time

        return self.best_subset, self.best_sum, time_taken, self.intermediate_solutions

    def _backtrack(self, index, current_subset, current_sum):
        """
        Recursive backtracking with pruning.
        """
        # Store intermediate solution
        if self.intermediate_solutions:
            last_best = self.intermediate_solutions[-1][0]
        else:
            last_best = float('inf')

        current_abs_sum = abs(current_sum)
        if current_abs_sum < last_best:
            self.intermediate_solutions.append((current_abs_sum, len(self.intermediate_solutions)))

        # Update best if current is better
        if current_abs_sum < self.best_sum:
            self.best_sum = current_abs_sum
            self.best_subset = current_subset.copy()

        # Base case: all elements processed
        if index == self.n:
            return

        # Pruning: check if we can potentially find a better solution
        # Calculate remaining sum that could be added/subtracted
        remaining_sum = sum(abs(self.sorted_integers[i]) for i in range(index, self.n))

        # If even with all remaining elements we can't beat current best, prune
        if abs(current_sum) - remaining_sum > self.best_sum:
            return

        # Branch 1: include current element
        current_subset.append(self.sorted_integers[index])
        self._backtrack(index + 1, current_subset, current_sum + self.sorted_integers[index])
        current_subset.pop()

        # Branch 2: exclude current element
        self._backtrack(index + 1, current_subset, current_sum)


def run_backtracking(integers):
    """
    Convenience function to run backtracking on an integer array.
    Returns: (best_subset, best_sum, time_taken, intermediate_solutions)
    """
    solver = BacktrackingSSP(integers)
    return solver.solve()


if __name__ == '__main__':
    from data_generator import generate_all_datasets

    datasets = generate_all_datasets()

    # Test on IA8 and IA10
    for name in ['IA8', 'IA10']:
        print(f"\n{'=' * 50}")
        print(f"Backtracking on {name}")
        print(f"{'=' * 50}")

        subset, sum_val, time_taken, intermediates = run_backtracking(datasets[name])

        print(f"Input array: {datasets[name]}")
        print(f"Best subset: {subset}")
        print(f"Best sum: {sum_val}")
        print(f"Time taken: {time_taken:.6f} seconds")
        print(f"Intermediate solutions recorded: {len(intermediates)}")
