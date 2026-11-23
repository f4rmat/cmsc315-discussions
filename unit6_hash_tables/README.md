# Unit 6 Discussion: Dictionaries as Hash Tables

## Overview

This assignment uses Python dictionaries to demonstrate hash table behavior.

## Learning Objectives

- Insert key-value pairs
- Retrieve values efficiently
- Update existing values
- Remove entries
- Understand hashing concepts

## Requirements

1. Create and populate a dictionary.
2. Demonstrate lookup operations.
3. Demonstrate update operations.
4. Demonstrate delete operations.
5. Test edge cases.
6. Create a real-world scenario.

## Discussion Board Reflection

After completing the programming assignment, add this reflection to your initial discussion post in LEO.

Your reflection should be approximately 150–200 words and address the following questions:

1. What concepts or skills did you learn while completing this assignment?
2. What challenges did you encounter, and how did you overcome them?
3. Explain how hash tables behave, what collisions are, and how hash tables can improve efficiency.
## Implementation Summary

I completed every TODO block using a Home Assistant smart-home theme, where each device name was a key and its current state was the value.

- **Insert:** I created an empty dictionary and added five devices, such as `living_room_light` and `front_door_lock`, then printed each device and state.
- **Lookup:** I retrieved the states of `front_door_lock` and `living_room_light` by key. Python hashed each key and went straight to its slot, giving O(1) average lookup time.
- **Update:** I changed `bedroom_humidifier` from `off` to `on`. The key hashed to the same slot, so the old value was overwritten and the size stayed at 5.
- **Delete:** I removed `outdoor_lights` with `pop()`, printed the dictionary before and after, and the size dropped to 4.
- **Edge cases:**
  1. Looking up a missing key (`garage_door`) with `.get()` returned `unavailable` instead of raising a `KeyError`.
  2. Deleting a missing key (`kitchen_fan`) with `.pop(key, None)` returned `None` instead of crashing.
  3. Assigning to a missing key (`hallway_motion`) inserted it as a new entry.

## Real-World Scenario

I simulated a Home Assistant "night check" that looked up entity IDs like `lock.front_door` before a bedtime routine. Entities that existed returned their state, and an unknown entity (`lock.back_door`) returned `not configured`. This showed how a smart-home system can check many devices quickly, because each lookup was O(1) on average instead of a scan through every device.

## How to Run

```bash
python3 unit6_discussion.py
```
