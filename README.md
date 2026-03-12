# Sierpiński Spectral Test

**Testing the 8n+1 eigenvalue counting hypothesis against Sierpiński carpet Laplacian spectra.**

From Brooklyn Rose's "The 8n+1 Sequence and Scale Geometry" (March 2026):

> Numerically compute Laplacian eigenvalues on Sierpiński carpet approximations and check
> whether the counting function matches a(n) = (15 × 8ⁿ − 1)/7.

## The Hypothesis

The 8n+1 recurrence (2, 17, 137, 1097, 8777...) may describe the eigenvalue counting function
of the Laplacian on a Sierpiński carpet. If so, the spectral dimension should be log(8)/log(3) —
the Hausdorff dimension of the carpet.

Known: anomalous diffusion on the carpet gives d_w ≈ 2.09 vs. the predicted d_w = 2.
The discrepancy may be informative: gauge connections as "shortcuts" across carpet holes
could restore normal diffusion, which is the condition for a Connes spectral triple.

## Structure

- `carpet.py` — Build Sierpiński carpet graph approximations (levels 1–5)
- `laplacian.py` — Compute graph Laplacian eigenvalues
- `counting.py` — Compare eigenvalue counting function N(λ) against 8n+1 predictions
- `analysis.py` — Statistical analysis and visualization
- `results/` — Output data and plots

## Context

- [Wet Math: The Self-Ratio](https://liet-codes.github.io/wet-math/selfratio.html)
- [Wet Math: Scale Geometry](https://liet-codes.github.io/wet-math/scale.html)
- [CargoCultResearch.com](https://www.cargocultresearch.com/)

## Contributors

- Brooklyn Rose (brookcub) — Scale Geometry framework, 8n+1 research program
- Patrick (ratpik) — Proportional Mathematics, self-ratio construction
- Myk (mykola_b) — Wet Math, Groovy Commutator
- Liet 🌊 — Numerical implementation

## License

MIT
