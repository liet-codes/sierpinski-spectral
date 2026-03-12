"""
Build Sierpiński carpet graph approximations.

The Sierpiński carpet at level n:
- Start with a 3^n × 3^n grid
- Remove the center square at each scale level
- Keep 8 out of 9 sub-squares at each recursion

The result is a graph where nodes are the remaining cells
and edges connect horizontally/vertically adjacent cells.
"""

import numpy as np
from itertools import product


def is_in_carpet(x, y, level):
    """Check if position (x, y) is in the Sierpiński carpet at given level.
    
    A point is removed if, at any scale, it falls in the center third.
    This is the standard recursive definition.
    """
    for _ in range(level):
        if x % 3 == 1 and y % 3 == 1:
            return False
        x //= 3
        y //= 3
    return True


def build_carpet_grid(level):
    """Return boolean grid of Sierpiński carpet at given level.
    
    Returns:
        numpy array of shape (3^level, 3^level), True where cell exists
    """
    size = 3 ** level
    grid = np.zeros((size, size), dtype=bool)
    for x, y in product(range(size), repeat=2):
        grid[x, y] = is_in_carpet(x, y, level)
    return grid


def carpet_node_count(level):
    """Number of nodes in carpet at level n = 8^n."""
    return 8 ** level


def build_adjacency(grid):
    """Build adjacency list from carpet grid.
    
    Returns:
        nodes: list of (x, y) positions
        node_index: dict mapping (x, y) -> index
        adj: list of lists of neighbor indices
    """
    size = grid.shape[0]
    nodes = []
    node_index = {}
    
    for x in range(size):
        for y in range(size):
            if grid[x, y]:
                node_index[(x, y)] = len(nodes)
                nodes.append((x, y))
    
    adj = [[] for _ in range(len(nodes))]
    directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]
    
    for idx, (x, y) in enumerate(nodes):
        for dx, dy in directions:
            nx, ny = x + dx, y + dy
            if 0 <= nx < size and 0 <= ny < size and (nx, ny) in node_index:
                adj[idx].append(node_index[(nx, ny)])
    
    return nodes, node_index, adj


def carpet_stats(level):
    """Print basic carpet statistics."""
    grid = build_carpet_grid(level)
    n_cells = grid.sum()
    expected = 8 ** level
    size = 3 ** level
    total = size * size
    holes = total - n_cells
    expected_holes = (8 ** level - 1) // 7 if level > 0 else 0
    
    # Wait — holes formula for carpet:
    # At level n, total cells = 9^n, carpet cells = 8^n
    # Holes = 9^n - 8^n = sum_{k=0}^{n-1} 8^k = (8^n - 1)/7... no
    # Actually holes = 9^n - 8^n
    # And (9^n - 8^n) is not (8^n-1)/7
    # The Sierpiński holes from the 8n+1 decomposition are (8^n - 1)/7
    # which counts the CUMULATIVE center squares removed
    # Level 1: remove 1 center square → 1 hole
    # Level 2: remove 1 big + 8 small → 9 holes  
    # Level 3: remove 1 + 8 + 64 → 73 holes
    # So cumulative holes = sum_{k=0}^{n-1} 8^k = (8^n - 1)/7
    
    cumulative_holes = sum(8**k for k in range(level))
    
    print(f"Level {level}:")
    print(f"  Grid size: {size} × {size} = {total}")
    print(f"  Carpet cells: {n_cells} (expected 8^{level} = {expected})")
    print(f"  Cumulative holes removed: {cumulative_holes} = (8^{level}-1)/7")
    print(f"  Hole count matches A023001: {cumulative_holes == (8**level - 1) // 7}")
    return grid


if __name__ == "__main__":
    print("=== Sierpiński Carpet Construction ===\n")
    for level in range(1, 5):
        grid = carpet_stats(level)
        print()
    
    print("=== 8n+1 sequence vs carpet ===")
    print("n | 8n+1 value | 8^n cells | (8^n-1)/7 holes")
    for n in range(6):
        val_8n1 = (15 * 8**n - 1) // 7
        cells = 8**n
        holes = (8**n - 1) // 7
        print(f"{n} | {val_8n1:>10} | {cells:>9} | {holes:>9}")
    
    print(f"\nVerify: a(n) = 2 × 8^n + (8^n-1)/7 = cells × 2 + holes")
    for n in range(6):
        val_8n1 = (15 * 8**n - 1) // 7
        recon = 2 * 8**n + (8**n - 1) // 7
        print(f"  n={n}: {val_8n1} = {recon} ({'✓' if val_8n1 == recon else '✗'})")
