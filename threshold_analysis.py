"""
Deeper analysis of eigenvalue thresholds at 8n+1 crossing points.

Key question: do the λ values where N(λ) hits 2, 17, 137 have
a consistent scaling ratio?
"""
import numpy as np
from carpet import build_carpet_grid
from laplacian import compute_eigenvalues

print("=== Eigenvalue Threshold Scaling at 8n+1 Crossings ===\n")

for level in range(2, 5):
    print(f"--- Level {level} ({8**level} nodes) ---")
    grid = build_carpet_grid(level)
    evals = np.sort(compute_eigenvalues(grid))
    
    targets = []
    for n in range(10):
        val = (15 * 8**n - 1) // 7
        if val <= len(evals):
            targets.append((n, val, evals[val-1]))
    
    print(f"  {'n':<4} {'a(n)':<8} {'λ threshold':<15} {'ratio to prev':<15}")
    for i, (n, val, lam) in enumerate(targets):
        if i > 0:
            ratio = lam / targets[i-1][2]
            print(f"  {n:<4} {val:<8} {lam:<15.6f} {ratio:<15.4f}")
        else:
            print(f"  {n:<4} {val:<8} {lam:<15.6f} {'—':<15}")
    
    # Check: ratio of thresholds vs ratio 8 or 9
    if len(targets) >= 3:
        r1 = targets[1][2] / targets[0][2]
        r2 = targets[2][2] / targets[1][2] if len(targets) > 2 else None
        print(f"\n  λ(17)/λ(2) = {r1:.4f}")
        if r2:
            print(f"  λ(137)/λ(17) = {r2:.4f}")
        print(f"  (compare: 8 = {8}, 9 = {9}, log(9)/log(8) = {np.log(9)/np.log(8):.4f})")
    print()

# Walk dimension estimate
print("=== Walk Dimension Estimate ===")
print("d_w = 2 * log(resistance scaling) / log(length scaling)")
print("For Sierpinski carpet, d_w is known to be ≈ 2.09 (numerical)")
print(f"If d_w = 2 exactly: d_s = 2 * d_H / d_w = 2 * {np.log(8)/np.log(3):.4f} / 2 = {np.log(8)/np.log(3):.4f}")
print(f"If d_w = 2.09:      d_s = 2 * {np.log(8)/np.log(3):.4f} / 2.09 = {2 * np.log(8)/np.log(3) / 2.09:.4f}")
print(f"\nOur level-3 estimate: d_s ≈ 1.8166")
print(f"Implied d_w = 2 * d_H / d_s = 2 * {np.log(8)/np.log(3):.4f} / 1.8166 = {2 * np.log(8)/np.log(3) / 1.8166:.4f}")
