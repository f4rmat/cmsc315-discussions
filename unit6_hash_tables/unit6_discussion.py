"""
Tamfor Dulin - CMSC 315 Unit 6 Discussion
Python Dictionaries as Hash Tables

This program uses Python dictionaries to simulate hash table behavior
(insert, lookup, update, delete, and edge cases) using basic Home Assistant
device states.
"""


def main():
    print("=== UNIT 6: DICTIONARIES AS HASH TABLES ===")

    # ===============================
    # 1. CREATE A HASH TABLE
    # ===============================
    print("\n=== INSERT OPERATIONS ===")

    # Create an empty dictionary. Internally, Python allocates a hash table.
    # When a key-value pair is added, Python runs the key through hash() to
    # compute an integer hash and maps it to a specific slot (bucket) in memory
    # for O(1) average-time insertion.
    ha_devices = {}

    # Add 5 key-value pairs mapping Home Assistant devices to their current states
    ha_devices["living_room_light"] = "on"
    ha_devices["front_door_lock"] = "locked"
    ha_devices["bedroom_humidifier"] = "off"
    ha_devices["office_plug"] = "on"
    ha_devices["outdoor_lights"] = "off"

    print("Initial Home Assistant device states:")
    for device, state in ha_devices.items():
        print(f"  {device}: {state}")

    # ===============================
    # 2. LOOKUP OPERATIONS
    # ===============================
    print("\n=== LOOKUP OPERATIONS ===")

    # To retrieve a value, Python hashes the key and jumps directly to its
    # memory slot instead of scanning every item in the dictionary.
    # This provides O(1) average-time lookup.
    lock_state = ha_devices["front_door_lock"]
    light_state = ha_devices["living_room_light"]

    print(f"Lookup 'front_door_lock'   -> {lock_state}")
    print(f"Lookup 'living_room_light' -> {light_state}")

    # ===============================
    # 3. UPDATE OPERATIONS
    # ===============================
    print("\n=== UPDATE OPERATIONS ===")

    print("Before update:", ha_devices)

    # Assigning a new value to an existing key hashes the key to the same slot
    # and overwrites the old value in place. Keys are unique, so no duplicate
    # entry is created.
    ha_devices["bedroom_humidifier"] = "on"

    print("After update: ", ha_devices)
    print("Size is still:", len(ha_devices))

    # ===============================
    # 4. DELETE OPERATIONS
    # ===============================
    print("\n=== DELETE OPERATIONS ===")

    print("Before deletion:", ha_devices)

    # Removing a key hashes it to find its slot and deletes the entry.
    # Internally, Python marks the slot as a dummy (tombstone) entry so
    # open-addressing probe chains for other keys remain intact.
    removed_state = ha_devices.pop("outdoor_lights")
    print(f"Removed 'outdoor_lights' (was: {removed_state})")

    print("After deletion: ", ha_devices)
    print("Size is now:", len(ha_devices))

    # ===============================
    # 5. EDGE CASES
    # ===============================
    print("\n=== EDGE CASES ===")

    # Edge Case 1: Lookup a missing key
    # Bracket access (ha_devices["garage_door"]) raises a KeyError.
    # Using .get() returns a default value safely when the key is absent.
    missing_lookup = ha_devices.get("garage_door", "unavailable")
    print(f"Edge Case 1 (Lookup missing key 'garage_door'): {missing_lookup}")

    # Edge Case 2: Delete a missing key safely
    # Using del on a missing key raises a KeyError. Passing None as a default
    # to .pop() prevents a crash when removing a device that does not exist.
    missing_delete = ha_devices.pop("kitchen_fan", None)
    print(f"Edge Case 2 (Safe delete of 'kitchen_fan'): returned {missing_delete}")

    # Edge Case 3: Update a missing key
    # Assigning to a key that does not exist does not cause an error;
    # the hash table treats it as a new insert.
    ha_devices["hallway_motion"] = "clear"
    print(f"Edge Case 3 (Update missing key 'hallway_motion'): inserted -> {ha_devices['hallway_motion']}")

    # ===============================
    # 6. REAL-WORLD SCENARIO: HOME ASSISTANT NIGHT CHECK
    # ===============================
    print("\n=== REAL-WORLD SCENARIO: HOME ASSISTANT NIGHT CHECK ===")

    # Home Assistant stores entity IDs and states in a key-value structure so
    # automations can check multiple devices in O(1) time per entity.
    entity_states = {
        "light.living_room": "on",
        "lock.front_door": "unlocked",
        "switch.office_desk": "off",
        "humidifier.bedroom": "on",
    }

    # Check a list of entities before running a bedtime routine
    for entity_id in ["light.living_room", "lock.front_door", "lock.back_door"]:
        state = entity_states.get(entity_id, "not configured")
        print(f"Entity '{entity_id}' -> {state}")


if __name__ == "__main__":
    main()
