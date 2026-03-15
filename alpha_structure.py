"""
Investigating the structure of α⁻¹ through Patrick's proportional framework.

Key questions:
1. Does the three-band table at (a=6, b=137) predict correction terms?
2. Does the eigenvalue counting function on the Sierpinski carpet 
   produce thresholds related to these values?
3. Is there a self-referential fixed-point structure?
"""
import numpy as np
from fractions import Fraction
from decimal import Decimal, getcontext
getcontext().prec = 50

print("=" * 70)
print("ALPHA STRUCTURE ANALYSIS")
print("=" * 70)

# === 1. THE CORRECTION SERIES ===
print("\n1. THE CORRECTION SERIES")
print("-" * 40)

alpha_inv = Decimal('137.035999177')
corrections = [
    (137, "+", "integer base"),
    (36, "+", "T(8) = 1+2+...+8"),
    (823, "-", "6×137+1 = ab+1"),
]

print(f"α⁻¹ = 137.035999177 (CODATA 2022)")
print(f"     = 137 + 36×10⁻³ - 823×10⁻⁹")
print()

# Structural decomposition of each term
print("Term decompositions:")
print(f"  137 = 8×17 + 1 = 8(8×2+1)+1  [8n+1 chain]")
print(f"   36 = T(8) = 6² = (2×3)²     [8th triangular = tiling unit squared]")
print(f"  823 = 6×137 + 1               [tiling unit × base + self-ratio]")
print(f"      = 2×3×(8×17+1) + 1")
print()

# Check self-referential structure
print("Self-referential structure:")
print(f"  If c₃ = 6×c₁ + 1, then:")
print(f"  α⁻¹ = c₁ + T(8)×10⁻³ - (6c₁+1)×10⁻⁹")
print(f"       = c₁(1 - 6×10⁻⁹) + 36×10⁻³ - 10⁻⁹")
print(f"  The constant is a fixed point of its own correction series")
print()

# === 2. THREE-BAND TABLE ===
print("\n2. THREE-BAND TABLE (a=6, b=137)")
print("-" * 40)

a, b = 6, 137
print(f"Invariant a={a}, Seed b={b}")
print(f"Bands: (a-1)b=5×137={5*137}, ab=6×137={6*137}, (a+1)b=7×137={7*137}")
print()

# Generate iteration values for each band
bands = {
    "(a+1)b+1": lambda n: (a+1)*n+1,
    "(a+1)b":   lambda n: (a+1)*n,
    "(a+1)b-1": lambda n: (a+1)*n-1,
    "ab+1":     lambda n: a*n+1,
    "ab":       lambda n: a*n,
    "ab-1":     lambda n: a*n-1,
    "(a-1)b+1": lambda n: (a-1)*n+1,
    "(a-1)b":   lambda n: (a-1)*n,
    "(a-1)b-1": lambda n: (a-1)*n-1,
}

# Collect all values from ab+1 row (the 823 track)
print("ab+1 track (the +1 branch):")
val = b
ab_plus_track = [b]
for i in range(6):
    val = a * val + 1
    ab_plus_track.append(val)
    print(f"  i={i}: {val}")

print(f"\nab track (pure scaling):")
val = b
for i in range(6):
    val = a * val
    print(f"  i={i}: {val}")

# === 3. COMPARE WITH EIGENVALUE DATA ===
print("\n3. EIGENVALUE THRESHOLD ANALYSIS")
print("-" * 40)

# Load eigenvalue data if available
try:
    from carpet import build_carpet_grid
    from laplacian import compute_eigenvalues
    
    for level in range(1, 4):
        grid = build_carpet_grid(level)
        evals = np.sort(compute_eigenvalues(grid))
        n_nodes = len(evals)
        
        # Check: at what λ does N(λ) cross the three-band values?
        targets = [685, 686, 821, 822, 823, 958, 959, 960]
        targets = [t for t in targets if t <= n_nodes]
        
        if targets:
            print(f"\nLevel {level} ({n_nodes} nodes):")
            for t in targets:
                lam = evals[t-1]
                print(f"  N(λ)={t}: λ={lam:.6f}")
except Exception as e:
    print(f"(Eigenvalue computation not available: {e})")

# === 4. THE UNIT SPIRAL CONNECTION ===
print("\n4. UNIT SPIRAL CONNECTION")
print("-" * 40)

print("The unit spiral (3n±1)/n pairs sum to 6 (always)")
print(f"At n=137:")
pos = Fraction(3*137 + 1, 137)
neg = Fraction(3*137 - 1, 137)
print(f"  (3×137+1)/137 = {pos} = {float(pos):.8f}")
print(f"  (3×137-1)/137 = {neg} = {float(neg):.8f}")
print(f"  Sum = {pos + neg} = {float(pos+neg)}")
print(f"  Positive: 412/137 ≈ 3.007299...")
print(f"  This is a π variant: 3 + 1/137")
print(f"  Deviation from π: {float(pos) - np.pi:.8f}")
print()

# The π connection
print("π approximants from the spiral at key values:")
for n in [7, 17, 137, 823, 4932]:
    approx = 3 + 1/n
    diff = approx - np.pi
    print(f"  n={n:>5}: 3+1/{n} = {approx:.10f}, diff from π: {diff:+.10f}")

# === 5. SELF-REFERENTIAL FIXED POINT ===
print("\n5. FIXED POINT ANALYSIS")
print("-" * 40)

print("If α⁻¹ = x satisfies x = 137 + 36×10⁻³ - (6x+1)×10⁻⁹:")
print("  x = 137.036 - 6×10⁻⁹ x - 10⁻⁹")
print("  x + 6×10⁻⁹ x = 137.036 - 10⁻⁹")
print("  x(1 + 6×10⁻⁹) = 137.035999999")
x_fixed = Decimal('137.035999999') / (1 + Decimal('6E-9'))
print(f"  x = 137.035999999 / (1 + 6×10⁻⁹)")
print(f"    = {x_fixed}")
print(f"  CODATA: 137.035999177")
print(f"  Difference: {x_fixed - Decimal('137.035999177')}")
print()

# What if we use the EXACT self-referential formula?
# α⁻¹ = 136 + 1 + T(8)×10⁻³ - (6×α⁻¹+1)×10⁻⁹
# α⁻¹ + 6×10⁻⁹ × α⁻¹ = 137 + 0.036 - 10⁻⁹
# α⁻¹(1 + 6×10⁻⁹) = 137.035999999
# This gives α⁻¹ ≈ 137.035999177... wait let me compute carefully

alpha_self = Decimal('137.035999999') / (Decimal('1') + Decimal('6E-9'))
print(f"Self-referential fixed point:")
print(f"  x(1 + 6×10⁻⁹) = 137.036 - 10⁻⁹ = 137.035999999")
print(f"  x = {alpha_self}")

# Hmm, this gives 137.035999177... let's see
residual = alpha_self - Decimal('137.035999177')
print(f"  Residual from CODATA: {residual}")

# === 6. BROOKLYN'S GENERATING FUNCTION ROOTS ===
print("\n6. GENERATING FUNCTION CONNECTION")
print("-" * 40)

print("Brooklyn's sequences: roots {5,9,10,12} or {6,7,11,12}")
print(f"Root sum: 5+9+10+12 = {5+9+10+12} = 36 = T(8)")
print(f"Root sum: 6+7+11+12 = {6+7+11+12} = 36 = T(8)")
print()
print(f"Root products:")
print(f"  5×9×10×12 = {5*9*10*12}")
print(f"  6×7×11×12 = {6*7*11*12}")
print()

# The three-band multipliers 5, 6, 7 are ALL roots of the second sequence!
print("*** KEY: {6, 7} appear as roots in sequence 2: {6,7,11,12} ***")
print("*** And 5 is a root in sequence 1: {5,9,10,12} ***")
print()
print("The three-band table uses a-1=5, a=6, a+1=7")
print("These are distributed across Brooklyn's two generating functions!")
print("Seq 1 contains 5 (the lower band)")
print("Seq 2 contains 6 and 7 (the middle and upper bands)")

# === 7. CUBE LADDER CONNECTION ===
print("\n7. CUBE LADDER DEPOSIT AT STEP 7")
print("-" * 40)
deposits = [3*n**2 + 3*n + 1 for n in range(11)]
print("Centered hexagonal deposits: ", deposits[:8])
print(f"Step 7 deposit: 3×6² + 3×6 + 1 = {deposits[6]}")
print(f"Note: step 7 uses n=6, and 6 is our invariant!")
print(f"The deposit 127 = 2⁷-1 = α⁻¹ at high energy")
print(f"And it occurs at the step where n = the tiling unit")
