"""
Tabu Search for the Subset Sum Problem.
"""
import random
import time
from collections import deque


class TabuSearchSSP:
    """
    Tabu Search for SSP.

    Solution representation: binary vector of length n
    Move: flip one bit (index i)
    Tabu list: stores recently flipped indices
    """

    def __init__(self, integers, tabu_tenure, max_iterations=10000):
        self.integers = integers
        self.n = len(integers)
        self.tabu_tenure = tabu_tenure
        self.max_iterations = max_iterations

    def _evaluate(self, solution):
        """Calculate the sum of the subset represented by binary solution."""
        total = 0
        for i in range(self.n):
            if solution[i] == 1:
                total += self.integers[i]
        return abs(total)

    def _get_neighbors(self, solution):
        """Generate all neighbors by flipping each bit."""
        neighbors = []
        for i in range(self.n):
            neighbor = solution.copy()
            neighbor[i] = 1 - neighbor[i]
            neighbors.append((i, neighbor))  # Store the flipped index
        return neighbors

    def _generate_initial_solution(self):
        """Generate a random initial solution."""
        return [random.randint(0, 1) for _ in range(self.n)]

    def solve(self, fixed_start=None):
        """
        Run tabu search.
        fixed_start: optional fixed initial solution
        Returns: (best_subset, best_sum, iterations, time_taken, intermediate_solutions)
        """
        start_time = time.perf_counter()

        # Initialize
        if fixed_start is not None:
            current_solution = fixed_start.copy()
        else:
            current_solution = self._generate_initial_solution()

        current_sum = self._evaluate(current_solution)

        best_solution = current_solution.copy()
        best_sum = current_sum

        # Tabu list: stores tuples of (iteration_added, flipped_index)
        # We use iteration number to determine when to remove from tabu
        tabu_list = deque(maxlen=self.tabu_tenure)

        # Track intermediate solutions for visualization
        intermediate_solutions = [(best_sum, 0)]

        for iteration in range(self.max_iterations):
            neighbors = self._get_neighbors(current_solution)

            best_neighbor = None
            best_neighbor_value = float('inf')
            best_flipped_index = -1

            # Find the best non-tabu move (or best overall if aspiration applies)
            for flipped_index, neighbor in neighbors:
                neighbor_value = self._evaluate(neighbor)

                is_tabu = flipped_index in tabu_list
                aspiration = neighbor_value < best_sum  # Aspiration criterion

                if (not is_tabu or aspiration) and neighbor_value < best_neighbor_value:
                    best_neighbor_value = neighbor_value
                    best_neighbor = neighbor
                    best_flipped_index = flipped_index

            if best_neighbor is not None:
                current_solution = best_neighbor
                current_sum = best_neighbor_value

                # Add to tabu list
                tabu_list.append(best_flipped_index)

                # Update best
                if current_sum < best_sum:
                    best_sum = current_sum
                    best_solution = current_solution.copy()
                    intermediate_solutions.append((best_sum, iteration + 1))
            else:
                # No valid move, stop
                break

        end_time = time.perf_counter()
        time_taken = end_time - start_time

        # Convert binary solution to subset
        best_subset = [self.integers[i] for i in range(self.n) if best_solution[i] == 1]

        return best_subset, best_sum, iteration + 1, time_taken, intermediate_solutions


# Tabu tenures for different problem sizes
# Should be proportional to problem size
TABU_TENURES = {
    8: [2, 3, 4],
    10: [3, 4, 5],
    50: [10, 15, 20],
    100: [20, 30, 40]
}


def run_tabu_search(integers, tenure_idx=0, num_runs=10, max_iterations=10000):
    """
    Run tabu search multiple times with different starting points.
    Returns the best solution found across all runs.

    tenure_idx: 0, 1, or 2 for small/medium/large tenure
    Returns: (best_subset, best_sum, avg_time, all_intermediate_solutions, best_run_idx)
    """
    n = len(integers)
    tenures = TABU_TENURES.get(n, [n // 4, n // 3, n // 2])
    tabu_tenure = tenures[tenure_idx]

    solver = TabuSearchSSP(integers, tabu_tenure, max_iterations)

    best_overall_subset = None
    best_overall_sum = float('inf')
    best_run_idx = -1
    all_intermediate_solutions = []
    total_time = 0

    for run in range(num_runs):
        subset, sum_val, iterations, time_taken, intermediates = solver.solve()
        total_time += time_taken
        all_intermediate_solutions.append(intermediates)

        if sum_val < best_overall_sum:
            best_overall_sum = sum_val
            best_overall_subset = subset
            best_run_idx = run

    avg_time = total_time / num_runs

    return best_overall_subset, best_overall_sum, avg_time, all_intermediate_solutions, best_run_idx


if __name__ == '__main__':
    from data_generator import generate_all_datasets

    datasets = generate_all_datasets()

    # Test on IA8 with 3 different tenures
    for i in range(3):
        print(f"\n{'=' * 50}")
        print(f"Tabu Search on IA8 - Tenure {i} ({TABU_TENURES[8][i]})")
        print(f"{'=' * 50}")

        subset, sum_val, avg_time, intermediates, best_run = run_tabu_search(
            datasets['IA8'], tenure_idx=i, num_runs=10, max_iterations=5000
        )

        print(f"Best subset sum across 10 runs: {sum_val}")
        print(f"Average time per run: {avg_time:.6f} seconds")
        print(f"Best run: {best_run}")
