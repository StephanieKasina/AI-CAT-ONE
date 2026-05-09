# Task 4 - Breadth First Search (BFS) and Depth First Search (DFS)

# Program outputs the search path from initial node to goal state

# ── GRAPH DEFINITION───
# This represents a map of connected nodes (like cities)
graph = {
    'A': ['B', 'C'],
    'B': ['A', 'D', 'E'],
    'C': ['A', 'F', 'G'],
    'D': ['B'],
    'E': ['B', 'H'],
    'F': ['C'],
    'G': ['C', 'I'],
    'H': ['E', 'J'],
    'I': ['G'],
    'J': ['H']
}

# ── BREADTH FIRST SEARCH (BFS) ───
def bfs(graph, start, goal):
    """
    BFS explores nodes LEVEL BY LEVEL
    Uses a QUEUE (First In First Out)
    Guarantees SHORTEST path
    """
    print(f"\n{'='*50}")
    print(f"BFS: Searching from '{start}' to '{goal}'")
    print(f"{'='*50}")

    # Queue holds [current_node, path_taken]
    queue = [[start, [start]]]
    visited = set()
    visited.add(start)

    print(f"Starting at node: {start}")
    print(f"Queue: {[start]}\n")

    while queue:
        # Take from FRONT of queue
        node, path = queue.pop(0)
        print(f"Visiting: {node} | Path so far: {' -> '.join(path)}")

        # Check if we reached the goal
        if node == goal:
            print(f"\n✓ GOAL '{goal}' FOUND!")
            print(f"✓ Final Path: {' -> '.join(path)}")
            print(f"✓ Path Length: {len(path)} nodes")
            return path

        # Add unvisited neighbors to END of queue
        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                new_path = path + [neighbor]
                queue.append([neighbor, new_path])
                print(f"  Added to queue: {neighbor}")

    print("Goal not found!")
    return None

# ── DEPTH FIRST SEARCH (DFS) ────
def dfs(graph, start, goal):
    """
    DFS explores nodes DEEP before going wide
    Uses a STACK (Last In First Out)
    Does NOT guarantee shortest path
    """
    print(f"\n{'='*50}")
    print(f"DFS: Searching from '{start}' to '{goal}'")
    print(f"{'='*50}")

    # Stack holds [current_node, path_taken]
    stack = [[start, [start]]]
    visited = set()
    visited.add(start)

    print(f"Starting at node: {start}")
    print(f"Stack: {[start]}\n")

    while stack:
        # Take from TOP of stack
        node, path = stack.pop()
        print(f"Visiting: {node} | Path so far: {' -> '.join(path)}")

        # Check if we reached the goal
        if node == goal:
            print(f"\n✓ GOAL '{goal}' FOUND!")
            print(f"✓ Final Path: {' -> '.join(path)}")
            print(f"✓ Path Length: {len(path)} nodes")
            return path

        # Add unvisited neighbors to TOP of stack
        for neighbor in reversed(graph[node]):
            if neighbor not in visited:
                visited.add(neighbor)
                new_path = path + [neighbor]
                stack.append([neighbor, new_path])
                print(f"  Added to stack: {neighbor}")

    print("Goal not found!")
    return None

# ── MAIN PROGRAM ───
print("=" * 50)
print("TASK 4 - SEARCH AND OPTIMIZATION")
print("CCS 2226 Foundations of AI - 2026")
print("=" * 50)

print("\nGraph Structure:")
for node, neighbors in graph.items():
    print(f"  {node} --> {neighbors}")

# Run BFS
start_node = 'A'
goal_node  = 'J'

bfs_path = bfs(graph, start_node, goal_node)
dfs_path = dfs(graph, start_node, goal_node)

# ── COMPARISON SUMMARY ───
print(f"\n{'='*50}")
print("COMPARISON SUMMARY")
print(f"{'='*50}")
print(f"Start Node : {start_node}")
print(f"Goal Node  : {goal_node}")
print(f"\nBFS Path: {' -> '.join(bfs_path)}")
print(f"DFS Path: {' -> '.join(dfs_path)}")
print(f"\nBFS Path Length: {len(bfs_path)} nodes")
print(f"DFS Path Length: {len(dfs_path)} nodes")
print(f"\nBFS finds SHORTEST path")
print(f"DFS finds A path (not always shortest)")
print(f"{'='*50}")
print("\n=== TASK 4 COMPLETE ===")