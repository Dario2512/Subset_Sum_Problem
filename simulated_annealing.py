"""
Simulated Annealing for the Subset Sum Problem.
"""
import random
import math
import time
import copy


class SimulatedAnnealingSSP:
    """
    Simulated Annealing for SSP.

    Solution representation: binary vector of length n
    Neighborhood: flip one random bit
    """

    def __init__(self, integers, initial_temperature, temperature_length,
                 cooling_ratio, max_iterations=100000):
        self.integers = integers
        self.n = len(integers)
        self.initial_temperature = initial_temperature
        self.temperature_length = temperature_length
        self.cooling_ratio = cooling_ratio
        self.max_iterations = max_iterations

    def _evaluate(self, solution):
        """Calculate the sum of the subset represented by binary solution."""
        total = 0
        for i in range(self.n):
            if solution[i] == 1:
                total += self.integers[i]
        return total

    def _get_random_neighbor(self, solution):
        """Generate a random neighbor by flipping one bit."""
        neighbor = solution.copy()
        i = random.randint(0, self.n - 1)
        neighbor[i] = 1 - neighbor[i]
        return neighbor

    def _generate_initial_solution(self):
        """Generate a random initial solution."""
        return [random.randint(0, 1) for _ in range(self.n)]

    def solve(self):
        """
        Run simulated annealing.
        Returns: (best_subset, best_sum, iterations, time_taken, intermediate_solutions, temperatures)
        """
        start_time = time.perf_counter()

        # Initialize
        current_solution = self._generate_initial_solution()
        current_sum = abs(self._evaluate(current_solution))

        best_solution = current_solution.copy()
        best_sum = current_sum

        # Track intermediate solutions and temperatures for visualization
        intermediate_solutions = [(best_sum, 0)]
        temperatures = [(self.initial_temperature, 0)]

        temperature = self.initial_temperature
        iteration = 0
        total_iterations = 0

        while temperature > 1e-6 and total_iterations < self.max_iterations:
            for _ in range(self.temperature_length):
                if total_iterations >= self.max_iterations:
                    break

                # Generate random neighbor
                neighbor = self._get_random_neighbor(current_solution)
                neighbor_sum = abs(self._evaluate(neighbor))

                # Calculate delta
                delta = neighbor_sum - current_sum

                # Accept or reject
                if delta < 0:
                    # Better solution, always accept
                    current_solution = neighbor
                    current_sum = neighbor_sum
                else:
                    # Worse solution, accept with probability
                    if temperature > 0:
                        acceptance_prob = math.exp(-delta / temperature)
                        if random.random() < acceptance_prob:
                            current_solution = neighbor
                            current_sum = neighbor_sum

                # Update best
                if current_sum < best_sum:
                    best_sum = current_sum
                    best_solution = current_solution.copy()
                    intermediate_solutions.append((best_sum, total_iterations))

                total_iterations += 1

            # Cool down
            temperature *= self.cooling_ratio
            iteration += 1
            temperatures.append((temperature, total_iterations))

        end_time = time.perf_counter()
        time_taken = end_time - start_time

        # Convert binary solution to subset
        best_subset = [self.integers[i] for i in range(self.n) if best_solution[i] == 1]

        return best_subset, best_sum, total_iterations, time_taken, intermediate_solutions, temperatures


# Parameter sets for each run
PARAMETER_SETS = [
    {"initial_temperature": 1500, "temperature_length": 500, "cooling_ratio": 0.9},
    {"initial_temperature": 15000, "temperature_length": 1500, "cooling_ratio": 0.99},
    {"initial_temperature": 5000, "temperature_length": 1000, "cooling_ratio": 0.95}
]


def run_simulated_annealing(integers, param_set_idx=0, max_iterations=100000):
    """
    Convenience function to run simulated annealing with a specific parameter set.
    param_set_idx: 0, 1, or 2
    Returns: (best_subset, best_sum, iterations, time_taken, intermediate_solutions, temperatures)
    """
    params = PARAMETER_SETS[param_set_idx]
    solver = SimulatedAnnealingSSP(integers, **params, max_iterations=max_iterations)
    return solver.solve()


if __name__ == '__main__':
    from data_generator import generate_all_datasets

    datasets = generate_all_datasets()

    # Test on IA8 with all 3 parameter sets
    for i, params in enumerate(PARAMETER_SETS):
        print(f"\n{'=' * 50}")
        print(f"SA on IA8 - Parameter Set {i}")
        print(f"  T0={params['initial_temperature']}, TL={params['temperature_length']}, CR={params['cooling_ratio']}")
        print(f"{'=' * 50}")

        subset, sum_val, iterations, time_taken, intermediates, temps = run_simulated_annealing(
            datasets['IA8'], param_set_idx=i, max_iterations=50000
        )

        print(f"Best subset sum: {sum_val}")
        print(f"Iterations: {iterations}")
        print(f"Time taken: {time_taken:.6f} seconds")
        print(f"Intermediate solutions recorded: {len(intermediates)}")
