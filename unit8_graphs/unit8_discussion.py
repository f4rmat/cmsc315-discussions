"""
===========================================================
BREADTH-FIRST SEARCH (BFS)
===========================================================
"""

from collections import deque


def bfs(graph, start):
    """
    TODO (Student):
    Implement Breadth-First Search (BFS).

    Requirements:
    - Use a queue to manage traversal order.
    - Track visited nodes to prevent revisiting nodes.
    - Visit nodes level by level.
    - Return the order in which nodes were visited.

    Add comments explaining:
    - Why a queue is used.
    - Why neighbors are added to the queue.
    - How BFS differs from depth-first traversal.
    """
    # Safely handle a missing start node or empty graph
    if start not in graph:
        return []

    # A queue (FIFO: First-In, First-Out) ensures nodes are processed in the
    # exact order they are discovered, which guarantees level-by-level traversal.
    # Unlike DFS (which uses a stack/recursion to dive deep down one branch first),
    # BFS finishes every node at distance k before visiting any node at distance k + 1.
    queue = deque([start])

    # A visited set prevents revisiting nodes and avoids infinite loops on cycles.
    visited = {start}
    order = []

    while queue:
        current = queue.popleft()
        order.append(current)

        # Adding unvisited neighbors to the back of the queue schedules them for
        # the next level while marking them visited immediately so they are not
        # enqueued multiple times.
        for neighbor in graph.get(current, []):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

    return order


def main():
    print("=== UNIT 8: BREADTH-FIRST SEARCH ===")

    # ===============================
    # TODO (Student): CREATE A GRAPH
    # ===============================
    #
    # Requirements:
    # 1. Create a graph using an adjacency list.
    # 2. Include at least 6 nodes.
    # 3. Include multiple connections between nodes.
    # 4. Clearly display the graph structure.
    # 5. Use comments to explain what the nodes and edges represent.

    print("\n=== GRAPH STRUCTURE ===")

    # Real-world example: a Home Assistant / Zigbee mesh network.
    # Nodes represent smart home devices and hubs.
    # Edges represent direct wireless mesh links between neighboring devices.
    mesh_graph = {
        "HA_Hub": ["Living_Room_Plug", "Hallway_Switch"],
        "Living_Room_Plug": ["HA_Hub", "Front_Door_Lock", "Patio_Light"],
        "Hallway_Switch": ["HA_Hub", "Bedroom_Humidifier", "Office_Plug"],
        "Front_Door_Lock": ["Living_Room_Plug"],
        "Patio_Light": ["Living_Room_Plug", "Garage_Sensor"],
        "Bedroom_Humidifier": ["Hallway_Switch"],
        "Office_Plug": ["Hallway_Switch", "Garage_Sensor"],
        "Garage_Sensor": ["Patio_Light", "Office_Plug"],
    }

    for node, neighbors in mesh_graph.items():
        print(f"  {node} -> {neighbors}")

    # ===============================
    # TODO (Student): BFS TRAVERSAL
    # ===============================
    #
    # Requirements:
    # 1. Select a starting node.
    # 2. Perform BFS traversal.
    # 3. Display the traversal order.
    # 4. Use comments to explain how BFS visits nodes level by level.
    # 5. Add at least one additional node or edge
    #    and demonstrate the updated traversal.

    print("\n=== BFS TRAVERSAL ===")

    # Starting from HA_Hub:
    # Level 0: HA_Hub
    # Level 1: Living_Room_Plug, Hallway_Switch
    # Level 2: Front_Door_Lock, Patio_Light, Bedroom_Humidifier, Office_Plug
    # Level 3: Garage_Sensor
    start_node = "HA_Hub"
    traversal = bfs(mesh_graph, start_node)
    print(f"BFS starting at '{start_node}': {traversal}")

    # Add a new node (Kitchen_Light) connected to Hallway_Switch and Living_Room_Plug
    mesh_graph["Kitchen_Light"] = ["Hallway_Switch", "Living_Room_Plug"]
    mesh_graph["Hallway_Switch"].append("Kitchen_Light")
    mesh_graph["Living_Room_Plug"].append("Kitchen_Light")

    updated_traversal = bfs(mesh_graph, start_node)
    print(f"BFS after adding 'Kitchen_Light': {updated_traversal}")

    # ===============================
    # TODO (Student): EDGE CASES
    # ===============================
    #
    # Demonstrate at least two edge cases.
    #
    # Example ideas:
    # - Start from a different node
    # - Use a disconnected graph
    # - Handle a missing start node safely
    # - Graph containing only one node
    # - Empty graph
    #
    # Explain what happens in each case.

    print("\n=== EDGE CASE TESTS ===")

    # Edge Case 1: Missing start node
    # bfs() checks if start is in the graph first and returns an empty list instead of crashing.
    print("Missing start node ('Unknown_Device'):", bfs(mesh_graph, "Unknown_Device"))

    # Edge Case 2: Disconnected graph
    # BFS only visits nodes reachable from the start node; isolated nodes are not visited.
    disconnected_graph = {
        "Hub": ["Lamp"],
        "Lamp": ["Hub"],
        "Shed_Sensor": [],  # Out of range / disconnected
    }
    print("Disconnected graph starting at 'Hub':", bfs(disconnected_graph, "Hub"))

    # Edge Case 3: Empty graph
    # Returns an empty list safely with no errors.
    print("Empty graph:", bfs({}, "Hub"))


if __name__ == "__main__":
    main()