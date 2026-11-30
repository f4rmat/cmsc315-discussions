"""
Tamfor Dulin - CMSC 315 Unit 7 Discussion
===========================================================
UNIT 7 DISCUSSION: SORTING ALGORITHMS (BUBBLE SORT VS MERGE SORT)
===========================================================

STUDENT INSTRUCTIONS:

This project explores two fundamental sorting algorithms:
- Bubble Sort (iterative, comparison-based)
- Merge Sort (recursive, divide-and-conquer)

Your goal is to demonstrate both your coding ability and your
understanding of algorithm efficiency and behavior.
"""

import random
import time


def bubble_sort(lst):
    """
    TODO (Student):
    Implement Bubble Sort.

    Requirements:
    - Create a copy of the original list.
    - Compare adjacent elements.
    - Swap elements when they are out of order.
    - Continue until the list is sorted.
    - Return the sorted list.
    - Add meaningful comments.

    """
    # Make a shallow copy so the original list is not modified in place
    arr = lst[:]
    n = len(arr)

    # Outer loop runs one pass for each element in the list
    for i in range(n):
        swapped = False

        # Inner loop compares adjacent items up to the last unsorted position
        # After each pass, the largest remaining value is in its final spot
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                # Swap the two elements if they are out of order
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True

        # Stop early if no swaps happened during this pass (list is already sorted)
        if not swapped:
            break

    return arr


def merge_sort(lst):
    """
    TODO (Student):
    Implement Merge Sort.

    Requirements:
    - Use recursion.
    - Divide the list into smaller halves.
    - Sort each half recursively.
    - Merge the sorted halves together.
    - Return the sorted list.
    - Add meaningful comments.

    """
    # Base case: a list with 0 or 1 items is already sorted
    if len(lst) <= 1:
        return lst[:]

    # Divide the list into two halves at the midpoint
    mid = len(lst) // 2
    left_half = merge_sort(lst[:mid])
    right_half = merge_sort(lst[mid:])

    # Merge the two sorted halves back into a single sorted list
    return merge(left_half, right_half)


def merge(left, right):
    """
    TODO (Student):
    Implement the merge step used by Merge Sort.

    Requirements:
    - Compare values from the left and right lists.
    - Build a new sorted result list.
    - Append any remaining values.
    - Return the merged sorted list.
    - Add meaningful comments.
    """
    result = []
    i = 0
    j = 0

    # Compare elements from both lists and append the smaller one
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    # Append any leftover elements from whichever list still has items
    result.extend(left[i:])
    result.extend(right[j:])

    return result


def main():
    print("=== UNIT 7: SORTING ALGORITHMS ===")

    # ===============================
    # TODO (Student): DATASET #1
    # ===============================
    #
    # Requirements:
    # 1. Create an unsorted list containing at least 7 values.
    # 2. Display the original list.
    # 3. Sort the list using Bubble Sort.
    # 4. Sort the same list using Merge Sort.
    # 5. Clearly label and display all results.

    print("\n=== DATASET #1 ===")
    # Home Assistant room temperature readings (in Fahrenheit)
    ha_temps = [72.4, 68.1, 75.0, 66.8, 70.2, 74.6, 69.5, 67.3]

    bubble_temps = bubble_sort(ha_temps)
    merge_temps = merge_sort(ha_temps)

    print("Original temperatures:", ha_temps)
    print("Bubble Sort result:   ", bubble_temps)
    print("Merge Sort result:    ", merge_temps)

    # ===============================
    # TODO (Student): DATASET #2
    # ===============================
    #
    # Requirements:
    # 1. Create a second dataset.
    # 2. Use different values than Dataset #1.
    # 3. Sort using both algorithms.
    # 4. Compare the results.

    print("\n=== DATASET #2 ===")
    # Home Assistant device names (strings)
    ha_devices = [
        "office_plug",
        "front_door_lock",
        "living_room_light",
        "bedroom_humidifier",
        "outdoor_lights",
        "hallway_motion",
        "kitchen_switch",
    ]

    bubble_devices = bubble_sort(ha_devices)
    merge_devices = merge_sort(ha_devices)

    print("Original devices:", ha_devices)
    print("Bubble Sort:     ", bubble_devices)
    print("Merge Sort:      ", merge_devices)
    print("Results match:   ", bubble_devices == merge_devices)

    # ===============================
    # TODO (Student): EDGE CASES
    # ===============================
    #
    # Demonstrate at least two edge cases.
    #
    # Example ideas:
    # - Empty list
    # - Already sorted list
    # - Reverse-sorted list
    # - List with duplicate values
    # - Single-element list
    #
    # Explain what happens in each case.

    print("\n=== EDGE CASE TESTS ===")

    # Edge Case 1: Empty list
    # Both algorithms return an empty list immediately without errors.
    # Bubble Sort skips its loops (n = 0) and Merge Sort hits its base case.
    empty_list = []
    print("Empty list -> Bubble:", bubble_sort(empty_list), "| Merge:", merge_sort(empty_list))

    # Edge Case 2: Single-element list
    # A 1-item list is already sorted, so both algorithms return a copy of it
    # with zero swaps or merges.
    single_item = [71.0]
    print("Single item -> Bubble:", bubble_sort(single_item), "| Merge:", merge_sort(single_item))

    # Edge Case 3: Already sorted list
    # Bubble Sort finishes in O(n) time after one pass because the swapped flag
    # stays False. Merge Sort still splits and merges in O(n log n) time.
    already_sorted = [65, 68, 70, 72, 75]
    print("Already sorted -> Bubble:", bubble_sort(already_sorted), "| Merge:", merge_sort(already_sorted))

    # Edge Case 4: List with duplicate values
    # Both algorithms keep duplicate values in their original relative order
    # (stable sorting) because comparisons use > and <=.
    duplicates = [70, 68, 70, 72, 68, 70]
    print("Duplicates -> Bubble:", bubble_sort(duplicates), "| Merge:", merge_sort(duplicates))

    # ===============================
    # PERFORMANCE TIMING COMPARISON
    # ===============================
    print("\n=== PERFORMANCE COMPARISON (1,000 SENSOR READINGS) ===")
    large_readings = [round(random.uniform(60.0, 85.0), 1) for _ in range(1000)]

    start = time.perf_counter()
    bubble_sort(large_readings)
    bubble_time = time.perf_counter() - start

    start = time.perf_counter()
    merge_sort(large_readings)
    merge_time = time.perf_counter() - start

    print(f"Bubble Sort time: {bubble_time:.6f} seconds")
    print(f"Merge Sort time:  {merge_time:.6f} seconds")

    # ===============================
    # REAL-WORLD SORTING EXAMPLE
    # ===============================
    # Home Assistant energy dashboard: rank devices by daily energy use (kWh)
    # so the biggest power users show up first. Merge Sort is used because its
    # O(n log n) time stays fast even with hundreds of devices and readings.
    print("\n=== REAL-WORLD EXAMPLE: DEVICES RANKED BY ENERGY USE ===")
    energy_use = [
        (1.8, "bedroom_humidifier"),
        (0.4, "front_door_lock"),
        (0.9, "living_room_light"),
        (2.6, "outdoor_lights"),
        (0.2, "hallway_motion"),
        (1.2, "office_plug"),
        (0.7, "kitchen_switch"),
    ]
    # Sort ascending by kWh, then reverse so the highest usage is first
    ranked = merge_sort(energy_use)[::-1]
    for kwh, device in ranked:
        print(f"{device}: {kwh} kWh")


if __name__ == "__main__":
    main()
