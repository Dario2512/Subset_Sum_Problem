"""
Visualization module for SSP algorithm runs.
Plots the cost (absolute sum) over iterations.
"""
import matplotlib.pyplot as plt
import os


def plot_run(intermediate_solutions, title, filename=None, show=False):
    """
    Plot the evolution of the best solution cost over iterations.

    Args:
        intermediate_solutions: list of (cost, iteration) tuples
        title: plot title
        filename: if provided, save to this file
        show: whether to display the plot
    """
    if not intermediate_solutions:
        print(f"No intermediate solutions to plot for {title}")
        return

    iterations = [sol[1] for sol in intermediate_solutions]
    costs = [sol[0] for sol in intermediate_solutions]

    plt.figure(figsize=(10, 6))
    plt.plot(iterations, costs, 'b-', linewidth=1.5)
    plt.xlabel('Iteration', fontsize=12)
    plt.ylabel('Best Solution Cost (|Sum|)', fontsize=12)
    plt.title(title, fontsize=14)
    plt.grid(True, alpha=0.3)

    # Add final cost as text
    if costs:
        plt.text(0.02, 0.98, f'Final Cost: {costs[-1]}',
                 transform=plt.gca().transAxes,
                 verticalalignment='top',
                 bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))

    plt.tight_layout()

    if filename:
        os.makedirs(os.path.dirname(filename) if os.path.dirname(filename) else '.', exist_ok=True)
        plt.savefig(filename, dpi=150, bbox_inches='tight')
        print(f"Saved plot to {filename}")

    if show:
        plt.show()

    plt.close()


def plot_comparison(data_dict, title, filename=None, show=False):
    """
    Plot comparison of multiple algorithm runs.

    Args:
        data_dict: dict of {label: intermediate_solutions}
        title: plot title
        filename: if provided, save to this file
        show: whether to display the plot
    """
    plt.figure(figsize=(12, 7))

    colors = ['blue', 'red', 'green', 'orange', 'purple', 'brown']

    for i, (label, intermediate_solutions) in enumerate(data_dict.items()):
        if not intermediate_solutions:
            continue

        iterations = [sol[1] for sol in intermediate_solutions]
        costs = [sol[0] for sol in intermediate_solutions]

        color = colors[i % len(colors)]
        plt.plot(iterations, costs, label=label, color=color, linewidth=1.5)

    plt.xlabel('Iteration', fontsize=12)
    plt.ylabel('Best Solution Cost (|Sum|)', fontsize=12)
    plt.title(title, fontsize=14)
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.tight_layout()

    if filename:
        os.makedirs(os.path.dirname(filename) if os.path.dirname(filename) else '.', exist_ok=True)
        plt.savefig(filename, dpi=150, bbox_inches='tight')
        print(f"Saved plot to {filename}")

    if show:
        plt.show()

    plt.close()


def create_results_plots(results, output_dir='plots'):
    """
    Create all required plots from results dictionary.
    Results format: {algorithm: {dataset: {param_set: (subset, sum, iterations, time, intermediates)}}}
    """
    os.makedirs(output_dir, exist_ok=True)

    for algorithm, datasets in results.items():
        for dataset_name, param_sets in datasets.items():
            if 'TS' in algorithm:
                # Tabu search has multiple runs, take the best run's intermediate solutions
                for tenure_idx, result in param_sets.items():
                    if isinstance(result, dict) and 'best_intermediates' in result:
                        plot_run(
                            result['best_intermediates'],
                            f"{algorithm} - {dataset_name} (Tenure {tenure_idx})",
                            f"{output_dir}/{algorithm}_{dataset_name}_tenure{tenure_idx}.png"
                        )
            elif isinstance(result, tuple) and len(result) >= 5:
                # Standard result with intermediate solutions
                for param_idx, result in param_sets.items():
                    if len(result) >= 5:
                        intermediates = result[4] if len(result) > 4 else []
                        plot_run(
                            intermediates,
                            f"{algorithm} - {dataset_name} (Param Set {param_idx})",
                            f"{output_dir}/{algorithm}_{dataset_name}_param{param_idx}.png"
                        )


def plot_algorithm_comparison(results, dataset_name, output_dir='plots'):
    """
    Compare all algorithms on a single dataset.
    """
    os.makedirs(output_dir, exist_ok=True)

    comparison_data = {}

    # Extract best run from each algorithm
    for algorithm, datasets in results.items():
        if dataset_name in datasets:
            param_sets = datasets[dataset_name]

            if 'TS' in algorithm:
                # For tabu, take the best run from first tenure
                if 0 in param_sets and 'best_intermediates' in param_sets[0]:
                    comparison_data[algorithm] = param_sets[0]['best_intermediates']
            else:
                # For others, take param set 0
                if 0 in param_sets and len(param_sets[0]) >= 5:
                    comparison_data[algorithm] = param_sets[0][4]

    if comparison_data:
        plot_comparison(
            comparison_data,
            f"Algorithm Comparison on {dataset_name}",
            f"{output_dir}/comparison_{dataset_name}.png"
        )


if __name__ == '__main__':
    # Test with dummy data
    dummy_data = [(100, 0), (80, 1), (60, 2), (40, 5), (20, 10), (10, 15), (5, 20), (2, 30), (0, 50)]
    plot_run(dummy_data, "Test Plot", "plots/test.png", show=False)
    print("Visualization module test complete.")
