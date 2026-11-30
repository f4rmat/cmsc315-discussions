# Unit 7 Discussion: Sorting Algorithms

## Overview

This assignment compares Bubble Sort and Merge Sort.

## Learning Objectives

- Implement Bubble Sort
- Implement Merge Sort
- Understand divide-and-conquer
- Compare algorithm efficiency

## Requirements

1. Test Bubble Sort and Merge Sort.
2. Use multiple datasets.
3. Demonstrate edge cases.
4. Analyze performance.
5. Create a real-world sorting example.

## Discussion Board Reflection

After completing the programming assignment, add this reflection to your initial discussion post in LEO.

Your reflection should be approximately 150–200 words and address the following questions:

1. What concepts or skills did you learn while completing this assignment?
2. What challenges did you encounter, and how did you overcome them?
3. Compare and constrast each sorting algorithm based on efficiency differences, tradeoffs made, and when to each.
## Implementation Summary

I implemented Bubble Sort (with an early stop when a pass made no swaps) and a recursive Merge Sort with its merge step. I tested both on two Home Assistant datasets: room temperature readings and device names. Both algorithms produced matching results.

## Edge Cases

I tested an empty list, a single-item list, an already sorted list, and a list with duplicate values. Both algorithms handled each case without errors.

## Performance

I timed both algorithms on 1,000 random sensor readings. Merge Sort ran much faster than Bubble Sort, which matched their O(n log n) and O(n^2) time complexities.

## Real-World Example

I ranked Home Assistant devices by daily energy use with Merge Sort so the biggest power users appeared first.

## How to Run

Run `python3 unit7_discussion.py` from the unit7_sorting folder.
