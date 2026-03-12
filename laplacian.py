"""
Compute graph Laplacian eigenvalues for Sierpiński carpet approximations.

The graph Laplacian L = D - A, where:
- D is the diagonal degree matrix
- A is the adjacency matrix

For the carpet, boundary nodes have degree 2-3, interior nodes have degree 4.
The eigenvalues of L give the vibrational modes of the carpet.
"""

import numpy as np
from scipy import sparse
from scipy.sparse.linalg import eigsh
from carpet import build_carpet_grid, build_adjacency


def build_laplacian(grid):
    """Build sparse graph Laplacian matrix for carpet grid.
    
    Returns:
        L: scipy sparse matrix (CSR format)
        nodes: list of (x, y) node positions
    """
    nodes, node_index, adj = build_adjacency(grid)
    n = len(nodes)
    
    row, col, data = [], [], []
    
    for i in range(n):
        degree = len(adj[i])
        # Diagonal: degree
        row.append(i)
        col.append(i)
        data.append(degree)
        # Off-diagonal: -1 for each neighbor
        for j in adj[i]:
            row.append(i)
            col.append(j)
            data.append(-1)
    
    L = sparse.csr_matrix((data, (row, col)), shape=(n, n))
    return L, nodes


def compute_eigenvalues(grid, k=None):
    """Compute eigenvalues of the graph Laplacian.
    
    Args:
        grid: boolean carpet grid
        k: number of eigenvalues to compute (None = all)
    
    Returns:
        eigenvalues: sorted numpy array
    """
    L, nodes = build_laplacian(grid)
    n = L.shape[0]
    
    if k is None or k >= n - 1:
        # Dense computation for small matrices
        eigenvalues = np.linalg.eigvalsh(L.toarray())
    else:
        # Sparse computation for large matrices
        # Get smallest k eigenvalues (which='SM' for smallest magnitude)
        eigenvalues = eigsh(L, k=k, which='SM', return_eigenvectors=False)
        eigenvalues = np.sort(eigenvalues)
    
    return eigenvalues


def eigenvalue_counting_function(eigenvalues, lambda_values):
    """Compute N(λ) = number of eigenvalues ≤ λ.
    
    This is the integrated density of states.
    """
    sorted_evals = np.sort(eigenvalues)
    counts = np.searchsorted(sorted_evals, lambda_values, side='right')
    return counts


if __name__ == "__main__":
    from carpet import build_carpet_grid
    
    print("=== Laplacian Eigenvalues for Sierpiński Carpet ===\n")
    
    for level in range(1, 4):
        print(f"--- Level {level} ---")
        grid = build_carpet_grid(level)
        n_nodes = grid.sum()
        print(f"  Nodes: {n_nodes}")
        
        eigenvalues = compute_eigenvalues(grid)
        
        # Remove near-zero eigenvalue (always exists for connected graph)
        nonzero = eigenvalues[eigenvalues > 1e-10]
        
        print(f"  Total eigenvalues: {len(eigenvalues)}")
        print(f"  Non-zero eigenvalues: {len(nonzero)}")
        print(f"  λ_min (nonzero): {nonzero[0]:.6f}")
        print(f"  λ_max: {eigenvalues[-1]:.6f}")
        print(f"  Spectral gap: {nonzero[0]:.6f}")
        
        # First 10 eigenvalues
        print(f"  First 10: {eigenvalues[:10].round(6)}")
        print()
