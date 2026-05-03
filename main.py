"""
Main runner for the SSP heuristic methods project.
Executes all algorithms, collects results, generates plots, and writes reports.
"""
import json
import os
from data_generator import generate_all_datasets
from backtracking import run_backtracking
from neighborhood_search import run_neighborhood_search
from simulated_annealing import run_simulated_annealing, PARAMETER_SETS
from tabu_search import run_tabu_search
from visualization import plot_run, plot_comparison, plot_algorithm_comparison


def run_all_experiments():
    """Run all experiments and collect results."""

    # Generate datasets
    print("=" * 60)
    print("STEP 1: GENERATING DATASETS")
    print("=" * 60)
    datasets = generate_all_datasets(seed=42, save=True)
    for name, arr in datasets.items():
        print(f"{name}: {len(arr)} integers, range [{min(arr)}, {max(arr)}]")

    results = {
        'backtracking': {},
        'neighborhood_search': {},
        'simulated_annealing': {},
        'tabu_search': {}
    }

    # =================================================================
    # STEP 2: BACKTRACKING (only on IA8 and IA10)
    # =================================================================
    print("\n" + "=" * 60)
    print("STEP 2: BACKTRACKING")
    print("=" * 60)

    for name in ['IA8', 'IA10']:
        print(f"\nRunning backtracking on {name}...")
        subset, sum_val, time_taken, intermediates = run_backtracking(datasets[name])
        results['backtracking'][name] = {
            'subset': subset,
            'sum': sum_val,
            'time': time_taken,
            'intermediates': intermediates
        }
        print(f"  Best sum: {sum_val}")
        print(f"  Time: {time_taken:.6f} seconds")
        print(f"  Intermediate solutions: {len(intermediates)}")

    # Compare TB-10/TB-8 vs 10/8 = 1.25
    tb8 = results['backtracking']['IA8']['time']
    tb10 = results['backtracking']['IA10']['time']
    ratio = tb10 / tb8
    print(f"\nTB-10/TB-8 = {ratio:.2f} vs 10/8 = 1.25")
    print(f"Ratio difference: {ratio / 1.25:.2f}x relative to linear")

    # =================================================================
    # STEP 3: NEIGHBORHOOD SEARCH (all 4 arrays)
    # =================================================================
    print("\n" + "=" * 60)
    print("STEP 3: NEIGHBORHOOD SEARCH")
    print("=" * 60)

    for name in ['IA8', 'IA10', 'IA50', 'IA100']:
        print(f"\nRunning neighborhood search on {name}...")
        subset, sum_val, iterations, time_taken, intermediates = run_neighborhood_search(
            datasets[name], max_iterations=50000
        )
        results['neighborhood_search'][name] = {
            'subset': subset,
            'sum': sum_val,
            'iterations': iterations,
            'time': time_taken,
            'intermediates': intermediates
        }
        print(f"  Best sum: {sum_val}")
        print(f"  Iterations: {iterations}")
        print(f"  Time: {time_taken:.6f} seconds")
        print(f"  Intermediate solutions: {len(intermediates)}")

    # Compare NS with backtracking for IA8 and IA10
    for name in ['IA8', 'IA10']:
        ns_sum = results['neighborhood_search'][name]['sum']
        ns_time = results['neighborhood_search'][name]['time']
        bt_sum = results['backtracking'][name]['sum']
        bt_time = results['backtracking'][name]['time']
        print(f"\n{name} comparison:")
        print(f"  Backtracking sum: {bt_sum}, NS sum: {ns_sum}, Diff: {ns_sum - bt_sum}")
        print(f"  BT/NS time ratio: {bt_time / ns_time:.2f}x")

    # =================================================================
    # STEP 4: SIMULATED ANNEALING (all 4 arrays, 3 parameter sets)
    # =================================================================
    print("\n" + "=" * 60)
    print("STEP 4: SIMULATED ANNEALING")
    print("=" * 60)

    for name in ['IA8', 'IA10', 'IA50', 'IA100']:
        results['simulated_annealing'][name] = {}
        for i, params in enumerate(PARAMETER_SETS):
            print(f"\nRunning SA on {name} with params {i}: {params}")
            subset, sum_val, iterations, time_taken, intermediates, temps = run_simulated_annealing(
                datasets[name], param_set_idx=i, max_iterations=100000
            )
            results['simulated_annealing'][name][i] = (
                subset, sum_val, iterations, time_taken, intermediates, temps
            )
            print(f"  Best sum: {sum_val}")
            print(f"  Iterations: {iterations}")
            print(f"  Time: {time_taken:.6f} seconds")
            print(f"  Intermediate solutions: {len(intermediates)}")

    # =================================================================
    # STEP 5: TABU SEARCH (all 4 arrays, 3 tenures)
    # =================================================================
    print("\n" + "=" * 60)
    print("STEP 5: TABU SEARCH")
    print("=" * 60)

    # Adjust iterations based on dataset size for reasonable runtime
    max_iter_map = {'IA8': 20000, 'IA10': 20000, 'IA50': 15000, 'IA100': 10000}

    for name in ['IA8', 'IA10', 'IA50', 'IA100']:
        results['tabu_search'][name] = {}
        max_iter = max_iter_map[name]
        for i in range(3):
            print(f"\nRunning TS on {name} with tenure idx {i} (max_iter={max_iter})...")
            subset, sum_val, avg_time, all_intermediates, best_run = run_tabu_search(
                datasets[name], tenure_idx=i, num_runs=10, max_iterations=max_iter
            )
            results['tabu_search'][name][i] = {
                'subset': subset,
                'sum': sum_val,
                'avg_time': avg_time,
                'all_intermediates': all_intermediates,
                'best_run': best_run,
                'best_intermediates': all_intermediates[best_run] if all_intermediates else []
            }
            print(f"  Best sum across 10 runs: {sum_val}")
            print(f"  Avg time per run: {avg_time:.6f} seconds")
            print(f"  Best run: {best_run}")
            print(f"  Best run intermediates: {len(all_intermediates[best_run]) if all_intermediates else 0}")

    # =================================================================
    # STEP 6: GENERATE PLOTS
    # =================================================================
    print("\n" + "=" * 60)
    print("STEP 6: GENERATING PLOTS")
    print("=" * 60)

    os.makedirs('plots', exist_ok=True)

    # Backtracking plots
    for name in ['IA8', 'IA10']:
        intermediates = results['backtracking'][name]['intermediates']
        plot_run(intermediates, f"Backtracking - {name}",
                 f"plots/backtracking_{name}.png")

    # Neighborhood search plots
    for name in ['IA8', 'IA10', 'IA50', 'IA100']:
        intermediates = results['neighborhood_search'][name]['intermediates']
        plot_run(intermediates, f"Neighborhood Search - {name}",
                 f"plots/neighborhood_search_{name}.png")

    # Simulated annealing plots (one per parameter set)
    for name in ['IA8', 'IA10', 'IA50', 'IA100']:
        for i in range(3):
            intermediates = results['simulated_annealing'][name][i][4]
            temps = results['simulated_annealing'][name][i][5]
            plot_run(intermediates, f"SA {name} (T0={PARAMETER_SETS[i]['initial_temperature']}, "
                                     f"TL={PARAMETER_SETS[i]['temperature_length']}, "
                                     f"CR={PARAMETER_SETS[i]['cooling_ratio']})",
                     f"plots/sa_{name}_param{i}.png")

    # Tabu search plots (best run for each tenure)
    for name in ['IA8', 'IA10', 'IA50', 'IA100']:
        for i in range(3):
            intermediates = results['tabu_search'][name][i]['best_intermediates']
            plot_run(intermediates, f"Tabu Search {name} (Tenure idx {i})",
                     f"plots/tabu_{name}_tenure{i}.png")

    # Comparison plots for each dataset
    for name in ['IA8', 'IA10', 'IA50', 'IA100']:
        comparison_data = {}

        # Backtracking
        if name in results['backtracking']:
            comparison_data['Backtracking'] = results['backtracking'][name]['intermediates']

        # Neighborhood search
        comparison_data['Neighborhood Search'] = results['neighborhood_search'][name]['intermediates']

        # Simulated annealing (param set 0)
        comparison_data['SA (Set 0)'] = results['simulated_annealing'][name][0][4]

        # Tabu search (tenure 0, best run)
        comparison_data['TS (Tenure 0)'] = results['tabu_search'][name][0]['best_intermediates']

        plot_comparison(comparison_data, f"Algorithm Comparison - {name}",
                        f"plots/comparison_{name}.png")

    # =================================================================
    # STEP 7: GENERATE SUMMARY REPORT
    # =================================================================
    print("\n" + "=" * 60)
    print("STEP 7: GENERATING SUMMARY REPORT")
    print("=" * 60)

    report = []
    report.append("=" * 60)
    report.append("SUBSET SUM PROBLEM - HEURISTIC METHODS PROJECT RESULTS")
    report.append("=" * 60)

    # Backtracking results
    report.append("\n--- BACKTRACKING RESULTS ---")
    for name in ['IA8', 'IA10']:
        r = results['backtracking'][name]
        report.append(f"{name}:")
        report.append(f"  Best sum: {r['sum']}")
        report.append(f"  Time: {r['time']:.6f} seconds")

    report.append(f"\nTB-10/TB-8 = {results['backtracking']['IA10']['time'] / results['backtracking']['IA8']['time']:.4f}")
    report.append(f"Expected (linear): 1.25")
    report.append(f"Actual ratio is much higher due to exponential complexity O(2^n)")

    # Neighborhood search results
    report.append("\n--- NEIGHBORHOOD SEARCH RESULTS ---")
    for name in ['IA8', 'IA10', 'IA50', 'IA100']:
        r = results['neighborhood_search'][name]
        report.append(f"{name}:")
        report.append(f"  Best sum: {r['sum']}")
        report.append(f"  Iterations: {r['iterations']}")
        report.append(f"  Time: {r['time']:.6f} seconds")

    # Simulated annealing results
    report.append("\n--- SIMULATED ANNEALING RESULTS ---")
    for name in ['IA8', 'IA10', 'IA50', 'IA100']:
        report.append(f"\n{name}:")
        for i, params in enumerate(PARAMETER_SETS):
            r = results['simulated_annealing'][name][i]
            report.append(f"  Param Set {i} (T0={params['initial_temperature']}, "
                          f"TL={params['temperature_length']}, CR={params['cooling_ratio']}):")
            report.append(f"    Best sum: {r[1]}")
            report.append(f"    Time: {r[3]:.6f} seconds")
            report.append(f"    Iterations: {r[2]}")

    # Tabu search results
    report.append("\n--- TABU SEARCH RESULTS ---")
    for name in ['IA8', 'IA10', 'IA50', 'IA100']:
        report.append(f"\n{name}:")
        for i in range(3):
            r = results['tabu_search'][name][i]
            report.append(f"  Tenure {i}:")
            report.append(f"    Best sum (10 runs): {r['sum']}")
            report.append(f"    Avg time: {r['avg_time']:.6f} seconds")

    # Comparisons
    report.append("\n--- COMPARISONS ---")
    for name in ['IA8', 'IA10']:
        bt_sum = results['backtracking'][name]['sum']
        ns_sum = results['neighborhood_search'][name]['sum']
        report.append(f"\n{name}:")
        report.append(f"  Backtracking sum: {bt_sum}")
        report.append(f"  NS sum: {ns_sum}, Diff: {ns_sum - bt_sum}")

    for name in ['IA8', 'IA10', 'IA50', 'IA100']:
        report.append(f"\n{name} algorithm sums:")
        ns_sum = results['neighborhood_search'][name]['sum']
        sa_sum = results['simulated_annealing'][name][0][1]
        ts_sum = results['tabu_search'][name][0]['sum']
        report.append(f"  NS: {ns_sum}")
        report.append(f"  SA (Set 0): {sa_sum}")
        report.append(f"  TS (Tenure 0): {ts_sum}")

    report_text = "\n".join(report)

    with open('results_summary.txt', 'w') as f:
        f.write(report_text)

    print(report_text)
    print("\n" + "=" * 60)
    print("Results saved to results_summary.txt")
    print("Plots saved to plots/ directory")
    print("=" * 60)

    # Save raw results to JSON (excluding large intermediate lists)
    json_results = {
        'backtracking': {},
        'neighborhood_search': {},
        'simulated_annealing': {},
        'tabu_search': {}
    }

    for name in ['IA8', 'IA10']:
        r = results['backtracking'][name]
        json_results['backtracking'][name] = {
            'sum': r['sum'],
            'time': r['time']
        }

    for name in ['IA8', 'IA10', 'IA50', 'IA100']:
        r = results['neighborhood_search'][name]
        json_results['neighborhood_search'][name] = {
            'sum': r['sum'],
            'time': r['time']
        }
        json_results['simulated_annealing'][name] = {}
        for i in range(3):
            r = results['simulated_annealing'][name][i]
            json_results['simulated_annealing'][name][i] = {
                'sum': r[1],
                'time': r[3]
            }
        json_results['tabu_search'][name] = {}
        for i in range(3):
            r = results['tabu_search'][name][i]
            json_results['tabu_search'][name][i] = {
                'sum': r['sum'],
                'avg_time': r['avg_time']
            }

    with open('results.json', 'w') as f:
        json.dump(json_results, f, indent=2)

    print("JSON results saved to results.json")

    return results


if __name__ == '__main__':
    results = run_all_experiments()
