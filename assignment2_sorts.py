"""
Assignment 2: Divide-and-Conquer Algorithms
Merge Sort and Quick Sort Implementation

This program compares Merge Sort and Quick Sort using:
1) Sorted data
2) Reverse sorted data
3) Random data

It records:
- Execution time
- Peak memory usage
"""

import random
import time
import tracemalloc


# ------------------------
# MERGE SORT
# ------------------------
def merge_sort(arr):
    """Sorts a list using Merge Sort and returns a new sorted list."""
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    return merge(left, right)


def merge(left, right):
    """Merges two sorted lists into one sorted list."""
    result = []
    i = j = 0

    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])
    return result


# ------------------------
# QUICK SORT
# ------------------------
def quick_sort(arr, low, high):
    """Sorts a list in place using Quick Sort."""
    if low < high:
        pivot_index = partition(arr, low, high)
        quick_sort(arr, low, pivot_index - 1)
        quick_sort(arr, pivot_index + 1, high)


def partition(arr, low, high):
    """Partitions the list around a pivot element."""
    pivot = arr[high]  # last element as pivot
    i = low - 1

    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]

    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1


# ------------------------
# PERFORMANCE MEASUREMENT
# ------------------------
def measure_performance(data, algorithm):
    """
    Measures execution time and peak memory usage
    for the given sorting algorithm.
    """
    arr = data.copy()

    tracemalloc.start()
    start_time = time.perf_counter()

    if algorithm == "merge":
        sorted_arr = merge_sort(arr)
    else:
        quick_sort(arr, 0, len(arr) - 1)
        sorted_arr = arr

    end_time = time.perf_counter()
    current, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    # Verify correctness
    if sorted_arr != sorted(data):
        raise ValueError("Sorting result is incorrect")

    return end_time - start_time, peak / 1024.0


# ------------------------
# MAIN FUNCTION
# ------------------------
if __name__ == "__main__":
    n = 5000  # input size

    # Create datasets
    sorted_data = list(range(n))
    reverse_sorted_data = list(range(n, 0, -1))
    random_data = random.sample(range(n * 2), n)

    datasets = {
        "Sorted": sorted_data,
        "Reverse Sorted": reverse_sorted_data,
        "Random": random_data
    }

    print("Dataset | Algorithm | Time (seconds) | Peak Memory (KB)")
    print("-------------------------------------------------------")

    for name, data in datasets.items():
        merge_time, merge_mem = measure_performance(data, "merge")
        quick_time, quick_mem = measure_performance(data, "quick")

        print(f"{name:14} | Merge Sort | {merge_time:.6f} | {merge_mem:.2f}")
        print(f"{name:14} | Quick Sort | {quick_time:.6f} | {quick_mem:.2f}")
        print()
