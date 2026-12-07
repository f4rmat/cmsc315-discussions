# Unit 8 Discussion: Breadth-First Search (BFS)

## Overview

In this assignment, I explored graph traversal using Breadth-First Search (BFS).

## What I Learned

- Represented a graph using an adjacency list
- Implemented BFS
- Used a queue in graph traversal
- Analyzed how BFS visits nodes level by level

## What I Completed

1. Created a graph modeling a Home Assistant / Zigbee smart home mesh network with 8 devices.
2. Performed a BFS traversal starting from the HA_Hub node.
3. Added a new node (Kitchen_Light) with two new edges and showed the updated traversal.
4. Demonstrated edge cases: a missing start node, a disconnected graph, and an empty graph.
5. Analyzed BFS behavior with level-by-level comments in the code.
6. Used a real-world graph example (devices as nodes, wireless mesh links as edges).

## Discussion Board Reflection

While working on this assignment, I learned how to store a graph as an adjacency list and how Breadth-First Search (BFS) visits nodes one level at a time using a queue and a visited set. Watching the search spread out from my Home Assistant hub showed me how BFS finds the fewest hops between devices.

One problem I ran into was the same node getting added to the queue more than once. For example, Garage_Sensor can be reached from both Patio_Light and Office_Plug. I fixed this by marking a node as visited as soon as I added it to the queue, instead of waiting until I took it out.

BFS checks every neighbor at the current distance before going any farther. Depth-First Search (DFS) uses a stack or recursion to follow one path as far as it can before backing up. BFS works well for finding the shortest route in an unweighted graph, reaching every device on a network, or finding how closely two people are connected on social media. DFS is a better fit for solving mazes, finding cycles, and working out the order of dependencies.
