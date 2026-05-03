"""
Module for generating random integer arrays for the Subset Sum Problem.
"""
import random
import json


def generate_integer_array(n, min_val=-100, max_val=100, seed=None):
    """
    Generate an array of n integers uniformly distributed over an interval centered at 0.
    """
    if seed is not None:
        random.seed(seed)
    return [random.randint(min_val, max_val) for _ in range(n)]


def generate_all_datasets(seed=42, save=True):
    """
    Generate the 4 required integer arrays: IA8, IA10, IA50, IA100.
    Returns a dictionary with the arrays and saves to JSON if requested.
    """
    datasets = {
        'IA8': generate_integer_array(8, -50, 50, seed),
        'IA10': generate_integer_array(10, -50, 50, seed + 1),
        'IA50': generate_integer_array(50, -100, 100, seed + 2),
        'IA100': generate_integer_array(100, -100, 100, seed + 3)
    }

    if save:
        with open('datasets.json', 'w') as f:
            json.dump(datasets, f, indent=2)

    return datasets


def load_datasets(filepath='datasets.json'):
    """Load datasets from a JSON file."""
    with open(filepath, 'r') as f:
        return json.load(f)


if __name__ == '__main__':
    datasets = generate_all_datasets()
    for name, arr in datasets.items():
        print(f"{name}: {arr}")
