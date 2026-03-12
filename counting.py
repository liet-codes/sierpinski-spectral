"""
Compare eigenvalue counting function N(λ) against 8n+1 predictions.

The key test from Brooklyn's paper:
Does the eigenvalue counting function of the Sierpiński carpet Laplacian
match a(n) = (15 × 8^n - 1) / 7?

Weyl's law for fractals: N(λ) ~ λ^(d_s/2) where d_s is the spectral dimension.
For the Sierpiński carpet, d_s = 2 * log(8) / log(9) ≈ 1.893
(if the walk dimension d_w = log(9)/log(3) = 2)

But measured d_w ≈ 2.09, giving d_s ≈ 2 * log(8)/log(9^{2.09/2}) ≈ different

The 8n+1 prediction: the counting function hits the values 2, 17, 137, 1097
at specific eigenvalue thresholds corresponding to scale boundaries.
"""

import numpy as np
from carpet import build_carpet_grid
from laplacian import compute_eigenvalues, eigenvalue_counting_function


def weyl_prediction(lambdas, d_s):
    """Weyl's law prediction: N(λ) ~ C * λ^(d_s/2)."""
    return lambdas ** (d_s / 2)


def find_8n1_thresholds(eigenvalues):
    """Find eigenvalue thresholds where N(λ) crosses 8n+1 values.
    
    Returns dict mapping 8n+1 value -> approximate eigenvalue threshold.
    """
    sorted_evals = np.sort(eigenvalues)
    targets = []
    for n in range(10):
        val = (15 * 8**n - 1) // 7
        if val <= len(sorted_evals):
            targets.append((n, val))
    
    thresholds = {}
    for n, target in targets:
        if target <= len(sorted_evals):
            # λ such that exactly 'target' eigenvalues are ≤ λ
            threshold = sorted_evals[target - 1]  # -1 for 0-indexing
            thresholds[n] = {
                'target_count': target,
                'threshold_lambda': threshold,
            }
    
    return thresholds


def analyze_spectral_dimension(eigenvalues):
    """Estimate spectral dimension from eigenvalue distribution.
    
    Uses log-log regression of N(λ) vs λ to estimate d_s/2.
    """
    sorted_evals = np.sort(eigenvalues)
    nonzero = sorted_evals[sorted_evals > 1e-10]
    
    # N(λ) for each eigenvalue
    N = np.arange(1, len(nonzero) + 1)
    
    # Log-log fit: log(N) = (d_s/2) * log(λ) + const
    log_lambda = np.log(nonzero)
    log_N = np.log(N)
    
    # Simple linear regression
    coeffs = np.polyfit(log_lambda, log_N, 1)
    d_s_over_2 = coeffs[0]
    d_s = 2 * d_s_over_2
    
    return d_s, coeffs


def run_analysis(max_level=4):
    """Run the full spectral analysis."""
    print("=== 8n+1 Spectral Test ===\n")
    
    # Target values
    print("8n+1 sequence: ", end="")
    for n in range(6):
        print(f"{(15 * 8**n - 1) // 7}", end=" ")
    print("\n")
    
    # Theoretical predictions
    d_H = np.log(8) / np.log(3)  # Hausdorff dimension
    d_s_pred = 2 * np.log(8) / np.log(9)  # Predicted spectral dimension (if d_w = 2)
    print(f"Hausdorff dimension d_H = log(8)/log(3) = {d_H:.6f}")
    print(f"Predicted spectral dimension d_s = 2*log(8)/log(9) = {d_s_pred:.6f}")
    print(f"(This assumes walk dimension d_w = 2, i.e., normal diffusion)")
    print()
    
    results = {}
    
    for level in range(1, max_level + 1):
        print(f"{'='*60}")
        print(f"LEVEL {level} (grid {3**level}×{3**level}, {8**level} nodes)")
        print(f"{'='*60}")
        
        grid = build_carpet_grid(level)
        
        print("Computing eigenvalues...", end=" ", flush=True)
        eigenvalues = compute_eigenvalues(grid)
        print(f"done. ({len(eigenvalues)} eigenvalues)")
        
        # Spectral dimension estimate
        d_s_est, coeffs = analyze_spectral_dimension(eigenvalues)
        print(f"\nEstimated spectral dimension: d_s ≈ {d_s_est:.4f}")
        print(f"  (predicted: {d_s_pred:.4f}, ratio: {d_s_est/d_s_pred:.4f})")
        
        # 8n+1 thresholds
        thresholds = find_8n1_thresholds(eigenvalues)
        if thresholds:
            print(f"\n8n+1 threshold crossings:")
            for n, info in sorted(thresholds.items()):
                print(f"  n={n}: N(λ) = {info['target_count']} at λ ≈ {info['threshold_lambda']:.6f}")
        
        # Eigenvalue ratios at scale boundaries
        nonzero = eigenvalues[eigenvalues > 1e-10]
        if len(nonzero) > 8:
            print(f"\nEigenvalue ratios (consecutive):")
            for i in range(min(8, len(nonzero)-1)):
                ratio = nonzero[i+1] / nonzero[i] if nonzero[i] > 0 else float('inf')
                print(f"  λ_{i+2}/λ_{i+1} = {ratio:.4f}")
        
        results[level] = {
            'eigenvalues': eigenvalues,
            'spectral_dim': d_s_est,
            'thresholds': thresholds,
        }
        print()
    
    return results


if __name__ == "__main__":
    results = run_analysis(max_level=3)
    
    print("\n" + "="*60)
    print("SUMMARY")
    print("="*60)
    print(f"\n{'Level':<8} {'Nodes':<10} {'d_s estimate':<15} {'d_s predicted':<15}")
    for level, data in results.items():
        n_nodes = 8 ** level
        print(f"{level:<8} {n_nodes:<10} {data['spectral_dim']:<15.4f} {2*np.log(8)/np.log(9):<15.4f}")
