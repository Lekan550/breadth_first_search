from collections import deque

# Graph represented as adjacency list
graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F'],
    'D': [],
    'E': ['F'],
    'F': []
}


# Standard BFS
def bfs(graph, start):
    visited = set()
    queue = deque([start])
    visited.add(start)
    result = []

    while queue:
        node = queue.popleft()
        result.append(node)

        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

    return result


# BFS to find shortest path
def bfs_shortest_path(graph, start, end):
    visited = set()
    queue = deque([[start]])
    visited.add(start)

    while queue:
        path = queue.popleft()
        node = path[-1]

        if node == end:
            return path

        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                new_path = list(path)
                new_path.append(neighbor)
                queue.append(new_path)

    return None


# BFS with level tracking
def bfs_levels(graph, start):
    visited = set([start])
    queue = deque([(start, 0)])
    levels = {start: 0}

    while queue:
        node, level = queue.popleft()

        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                levels[neighbor] = level + 1
                queue.append((neighbor, level + 1))

    return levels


# BFS to check if path exists
def bfs_path_exists(graph, start, end):
    if start == end:
        return True

    visited = set([start])
    queue = deque([start])

    while queue:
        node = queue.popleft()

        for neighbor in graph[node]:
            if neighbor == end:
                return True
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

    return False


# Test the implementations
print("Graph:", graph)
print("\n--- BFS traversal from 'A' ---")
print(bfs(graph, 'A'))

print("\n--- Shortest path from 'A' to 'F' ---")
print(bfs_shortest_path(graph, 'A', 'F'))

print("\n--- BFS with levels from 'A' ---")
levels = bfs_levels(graph, 'A')
for node, level in sorted(levels.items()):
    print(f"Node {node}: Level {level}")

print("\n--- Path exists from 'A' to 'F'? ---")
print(bfs_path_exists(graph, 'A', 'F'))

print("\n--- Path exists from 'A' to 'Z'? ---")
print(bfs_path_exists(graph, 'A', 'Z') if 'Z' in graph else False)

# Example with numbers
print("\n\n=== Numeric Graph Example ===")
numeric_graph = {
    1: [2, 3],
    2: [4, 5],
    3: [6, 7],
    4: [],
    5: [8],
    6: [],
    7: [],
    8: []
}

print("Graph:", numeric_graph)
print("BFS from node 1:", bfs(numeric_graph, 1))
print("Shortest path from 1 to 8:", bfs_shortest_path(numeric_graph, 1, 8))

# Tree example
print("\n\n=== Binary Tree BFS (Level Order) ===")


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def bfs_tree(root):
    if not root:
        return []

    result = []
    queue = deque([root])

    while queue:
        node = queue.popleft()
        result.append(node.val)

        if node.left:
            queue.append(node.left)
        if node.right:
            queue.append(node.right)

    return result


# Create tree
root = TreeNode(1)
root.left = TreeNode(2)
root.right = TreeNode(3)
root.left.left = TreeNode(4)
root.left.right = TreeNode(5)
root.right.right = TreeNode(6)

print("Tree BFS (level order):", bfs_tree(root))