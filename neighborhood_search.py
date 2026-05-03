"""
Neighborhood Search (Hill Climbing) for the Subset Sum Problem.
Uses bit-flip neighborhood: adding or removing one element at a time.
"""
import random
import time
import copy


class NeighborhoodSearchSSP:
    """
    Neighborhood Search for SSP.

    Solution representation: binary vector of length n
    - 1 means element is included in subset
    - 0 means element is excluded

    Neighborhood: all solutions at Hamming distance 1 (flip one bit)
    """

    def __init__(self, integers, max_iterations=10000, random_start=True):
        self.integers = integers
        self.n = len(integers)
        self.max_iterations = max_iterations
        self.random_start = random_start

    def _evaluate(self, solution):
        """Calculate the sum of the subset represented by binary solution."""
        total = 0
        for i in range(self.n):
            if solution[i] == 1:
                total += self.integers[i]
        return total

    def _get_neighbors(self, solution):
        """Generate all neighbors by flipping each bit."""
        neighbors = []
        for i in range(self.n):
            neighbor = solution.copy()
            neighbor[i] = 1 - neighbor[i]  # Flip bit
            neighbors.append(neighbor)
        return neighbors

    def _generate_initial_solution(self):
        """Generate a random initial solution."""
        if self.random_start:
            return [random.randint(0, 1) for _ in range(self.n)]
        else:
            return [0] * self.n

    def solve(self):
        """
        Run neighborhood search (hill climbing with best improvement).
        Returns: (best_subset_indices, best_sum, iterations, time_taken, intermediate_solutions)
        """
        start_time = time.perf_counter()

        # Initialize
        current_solution = self._generate_initial_solution()
        current_sum = self._evaluate(current_solution)
        current_abs_sum = abs(current_sum)

        best_solution = current_solution.copy()
        best_sum = current_abs_sum

        # Track intermediate solutions for visualization
        intermediate_solutions = [(best_sum, 0)]

        iteration = 0
        improved = True

        while improved and iteration < self.max_iterations:
            improved = False
            neighbors = self._get_neighbors(current_solution)

            best_neighbor = None
            best_neighbor_value = current_abs_sum

            for neighbor in neighbors:
                neighbor_sum = abs(self._evaluate(neighbor))
                if neighbor_sum < best_neighbor_value:
                    best_neighbor_value = neighbor_sum
                    best_neighbor = neighbor

            if best_neighbor is not None and best_neighbor_value < current_abs_sum:
                current_solution = best_neighbor
                current_abs_sum = best_neighbor_value
                improved = True

                if current_abs_sum < best_sum:
                    best_sum = current_abs_sum
                    best_solution = current_solution.copy()
                    intermediate_solutions.append((best_sum, iteration + 1))

            iteration += 1

        end_time = time.perf_counter()
        time_taken = end_time - start_time

        # Convert binary solution to subset
        best_subset = [self.integers[i] for i in range(self.n) if best_solution[i] == 1]

        return best_subset, best_sum, iteration, time_taken, intermediate_solutions


def run_neighborhood_search(integers, max_iterations=10000, random_start=True):
    """
    Convenience function to run neighborhood search.
    Returns: (best_subset, best_sum, iterations, time_taken, intermediate_solutions)
    """
    solver = NeighborhoodSearchSSP(integers, max_iterations, random_start)
    return solver.solve()


if __name__ == '__main__':
    from data_generator import generate_all_datasets

    datasets = generate_all_datasets()

    # Test on all arrays
    for name in ['IA8', 'IA10', 'IA50', 'IA100']:
        print(f"\n{'=' * 50}")
        print(f"Neighborhood Search on {name}")
        print(f"{'=' * 50}")

        subset, sum_val, iterations, time_taken, intermediates = run_neighborhood_search(
            datasets[name], max_iterations=10000
        )

        print(f"Input array (first 10): {datasets[name][:10]}...")
        print(f"Best subset sum: {sum_val}")
        print(f"Iterations: {iterations}")
        print(f"Time taken: {time_taken:.6f} seconds")
        print(f"Intermediate solutions recorded: {len(intermediates)}")
