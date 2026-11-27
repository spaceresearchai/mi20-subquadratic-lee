# No Finite-Dimensional Extremizer for Subquadratic Lee Constants (Problem MI-20) — Version 4

**Author:** Marcio Díaz ([Space Research AI](https://spaceresearch.ai), `marcio.diaz@gmail.com`)  
**Date:** November 27, 2026  
**Target:** Open Problem **MI-20** (*Sharp subquadratic Lee constants for sums of matrices*) in [OpenProblemsInNLA](https://github.com/ajt60gaibb/OpenProblemsInNLA/blob/main/matrix-inequalities-and-norms/MI-20/README.md)  
**Zenodo Version 4 Record:** DOI [`10.5281/zenodo.24612832`](https://doi.org/10.5281/zenodo.24612832) (Concept DOI [`10.5281/zenodo.24591860`](https://doi.org/10.5281/zenodo.24591860); Version 1 DOI `10.5281/zenodo.24591861` archived in upstream `OpenProblemsInNLA` PR #397; Version 3 DOI `10.5281/zenodo.24608035`)

## Scope and Status

This Version 4 release delivers a comprehensive structural and quantitative breakthrough on Problem **MI-20**, paired with:
1. A complete **11-module Lean 4.33.1 + Mathlib** formalization (**13,770 lines, 40 audited top-level theorems, zero `sorry`, zero compiler warnings, standard axioms `[propext, Classical.choice, Quot.sound]` only**) plus a standalone zero-dependency companion Lean proof (`MI20_FormalProof.lean`, 1,004 lines).
2. A **100% zero-floating-point, zero-external-dependency** master certificate verifier (`python3 -B -S verify_all_exact_certificates.py`, stdlib only) checking all exact rational lower and upper certificates in **0.32 seconds**.

### Main Results (Theorems 1–13)

- **Theorem 1** *(Lean 4 verified)*: Strict infinite-dimensional hierarchy $1 = C_{p,m}(1) < C_{p,m}(2) < \dots < C_{p,m}(n) < C_{p,m}(n+1) < \dots < C_{p,m}(\infty)$ for every $1 < p < 2$ and $m \ge 2$ over both $\mathbb{C}$ and $\mathbb{R}$, plus **Corollary 1** transferring the strict hierarchy to concave-function Lee constants via Xing Li's Theorem 1.1 (`arXiv:2608.25989`).
- **Theorem 2 & Theorem 8**: Infinite-rank and proper co-isometry obstruction on separable Hilbert spaces $\mathcal{H}$: every attaining tuple in $(\mathcal{S}_p(\mathcal{H}))^m$ must have every $A_k$ of infinite rank, $\ker(S) \cap \overline{\operatorname{ran}(H)} = \{0\}$ unconditionally, onto-isometric polar factors $U_k U_k^* = I_{\overline{\operatorname{ran}(H)}}$, and $0 \in \sigma(H^{-1/2}|A_k|H^{-1/2})$ for every $k$.
- **Theorem 3** *(Lean 4 verified for $1 < p < 2$ and $p = 3/2$)*: Universal $2\times 2$ collapse $C_{p,m}(2) = C_{p,m}^{\mathbb{R}}(2) = C_{p,2}(2)$ for all $m \ge 2$ and $p > 1$, with exact algebraic evaluations at $p = 3/2$ and $p = 4/3$.
- **Theorem 4** *(Lean 4 verified at $p = 3/2$; zero-float Python certified across $p \in \{3/2, 4/3, 5/4\}$)*: Explicit small-integer $2\times 3$ witnesses strictly surpassing $C_{p,m}(2)$.
- **Proposition 5** *(Lean 4 verified)*: Exact $p = 2$ phase-transition mechanism showing that for every $p \ge 2$, every finite-dimensional global maximizer must satisfy $\ker(S) \cap \operatorname{ran}(H) \neq \{0\}$.
- **Same-Dimension Lemma 2$'$ & Theorem 5** *(Lean 4 verified)*: Unitary-free exact PSD-splitting and POVM infimum reformulations of $(C_{p,m}(n))^{-p}$ at fixed finite dimension $n$, plus the $m = 2$ orthogonal-projection corollary.
- **Theorem 6** *(Lean 4 verified anchored at $p_0 = 1$, including $p_1 = 2$)*: Complex-interpolation log-convexity of $1/p \mapsto \log C_{p,m}(n)$ via Hadamard's three-lines theorem (attributing the $n = \infty$ argument to Sidney Holden, Sept. 13, 2026, §6, and extending/formalizing it at every fixed $n \ge 1$).
- **Theorem 7 & Proposition 8**: Concentration-compactness dichotomy in $(\mathcal{S}_p(\ell^2))^m$ ruling out mass splitting; exact two-term quadratic asymptotic law $C_{p,m}(2) = 1 + c_2(p-1)^2 - c_2(p-1)^3 + O((p-1)^4)$ as $p \to 1^+$.
- **Theorem 9** *(Lean 4 verified)*: **Universal Commutator Theorem** $[D, G_j^\kappa - D G_j^{\kappa-1} D] = 0$ on Holden's positive power system, **Power-Variance Lemma**, and **Top-Eigenspace Spectral Dichotomy** on $E_{\max} = \ker(D - d_{\max}I)$.
- **Theorem 10** *(Lean 4 verified — solves Open Question 2)*: **Universal Pure-Algebraic Upper Bound** $\sigma_+(\Lambda) \le (m-1)\frac{(\kappa-1)^{\kappa-1}}{\kappa^\kappa}$ for ALL $1 < p < 2$ and ALL $m \ge 2$, giving closed-form radical caps $\Lambda < 891/100$ ($p = 4/3, m = 2$) and $\Lambda < 472/100$ ($p = 3/2, m = 2$), the **first dimension-free non-asymptotic quadratic bound** $\ln C_{p,m}(\infty) \le \frac{m^2-1}{2p^2}(p-1)^2$, and the Lambert-$W$ asymptotic constant $K_m = \frac{c_m^2+2c_m}{2}$ ($K_2 \approx 0.317236$).
- **Theorem 10A** *(NEW in v4, Lean 4 verified)*: **Sharp One-Line Universal Bound** $(1+h_+(\Lambda))^{2\kappa-1}(h_+(\Lambda)-1) \le (m-1)\frac{(2\kappa-1)^{2\kappa-1}}{\kappa^{2\kappa}}$ for ALL $1 < p < 2$ and ALL $m \ge 2$ — strictly dominating Theorem 10 everywhere, **exact in the limit $p \to 2^-$** (recovering Qiu / Tang–Zhang's Frobenius constant $C_{2,m} = \sqrt{(1+\sqrt{m})/2}$ for all $m \ge 2$), and beating Holden's computer-assisted upper bounds at $p = 3/2$ ($\Lambda < 451/100 \implies C_{3/2,2} \le 1.039968$), $p = 5/4$, $p = 5/3$, and $p = 7/4$ in a single algebraic line.
- **Theorem 10B** *(NEW in v4, Lean 4 verified)*: **Coupled Two-Function Bound & $C^\infty$-Flat Super-Exponential Collapse Law at $p \to 2^-$** proving $0 < C_{p,2}(\infty) - C_{p,2}(2) = O\bigl((1+\sqrt{2})^{-\frac{2(p-1)}{2-p}}\bigr)$ as $p \to 2^-$ — pinning $C_{p,2}(\infty)$ to **14 digits at $p = 1.95$** (`gap 1.98e-14`), **10 digits at $p = 1.90$** (`gap 1.27e-10`), **7 digits at $p = 1.85$** (`gap 7.18e-8`), beating Holden by **$471\times$ at $p = 7/4$** and **$69\times$ at $p = 5/3$** with zero SDP, and proving complete-square caps $\Lambda < 447/100$ ($C_{3/2,2} \le 1.037312$, $9.1\times$ tighter than Holden) and $\Lambda < 866/100$ ($C_{4/3,2} \le 1.019895$).
- **Theorem 10C** *(NEW in v4, Lean 4 verified)*: **Two-Line Pure-Algebraic Bessel Bound at $p = 4/3$ for ALL $m \ge 2$** giving $C_{4/3,2}(\infty) \le 1.018930$ ($16\times$ tighter than Thm 10, zero SDP), $C_{4/3,3}(\infty) \le 1.032735$ (vs. tree $1.031864$, $20\times$ tighter than Thm 10, zero SDP), $C_{4/3,4}(\infty) \le 1.043885$, and $C_{4/3,10}(\infty) \le 1.087759$.
- **Theorem 11** *(zero-float certified)*: Explicit **self-similar infinite-tree extremizers** on $\ell^2(\mathcal{T}_s)$ (with sharp $\mathcal{S}_p$-summability $(m-1)\sum d_i^{2\kappa} < 1$) yielding zero-float certified $42\times 42$ world-record lower bounds (`lower_record_certificates.json`):
  - $C_{4/3,2}(\infty) > 1.0183715755$ *(strictly exceeding Holden's `1.018371575`)*,
  - $C_{3/2,2}(\infty) > 1.03643716806$ *(strictly exceeding our $n = 14$ PSD `1.036437168055`)*.
- **Theorem 12** *(UPGRADED in v4, zero-float certified)*: Unconditional **Two-State Pinch 2-letter reduction** with strictly convex trapezoid hulls ($\sigma_+'(\Lambda) = (h_+/(1+h_+))^{2\kappa-2}$) and ray-free State-2 bases (`upper_bound_certificates.json`, 18 pieces verified in `0.32s` with zero floats):
  - $C_{4/3,2}(\infty) \le (21511/20000)^{1/4} \approx 1.0183748167$ *(**52.1× tighter** than Holden's 184-identity bound `1.0185404735`, with zero facial projection on all 7 pieces)*,
  - $C_{3/2,2}(\infty) \le (890677/800000)^{1/3} \approx 1.0364382131$ *(**7,795× tighter** than Holden's `1.0445834539`, total enclosure width $1.05\times 10^{-6}$)*,
  - Combined with Theorems 6, 10A, and 10B, this strictly improves the best known certified upper bound on $C_{p,2}(\infty)$ across **every** $p \in (1, 2)$ (up to $7.8\times 10^{10}\times$ near $p = 2$).
- **Theorem 13** *(NEW in v4)*: Exact **$p \to 1^+$ Baker–Campbell–Hausdorff Lie–Trotter operator limit** $\operatorname{Dexp}_{-M_j}[U_j^2] = 4a_L e^{-M_j} - 2\Phi_{\lim,j}$, hyperbolic eigenbasis identities $(W^2)_{ii} = 1 + 4a_L$ and $(W^2)_{ij} = 2(\frac{\Delta_{ij}}{\tanh\Delta_{ij}} - 1)W_{ij}$, geometric tree limit $K_2^{\mathrm{tree}}(\infty) = 0.2259284\dots$, and sharp $\mathcal{S}_p$-summability criterion $(m-1)\sum_{i=2}^s d_i^{2\kappa} < 1$.

Problem **MI-20** asks for the exact closed-form value of $C_p(m) = C_{p,m}(\infty)$ for all $1 < p < 2$ and $m \ge 2$, and therefore **remains Open**.

## Reproduction Commands

```bash
# 1. Full 11-module Lean 4.33.1 + Mathlib build & 40-theorem axiom audit (0 sorry, 0 warnings):
cd lean && lake build && lake env lean MI20/AxiomAudit.lean

# 2. Standalone zero-dependency Lean 4 certificate check:
lean MI20_FormalProof.lean

# 3. 100% zero-float master certificate verifier (Python 3 stdlib ONLY; Suites 1-4 in 0.32s):
python3 -B -S verify_all_exact_certificates.py

# 4. Individual Theorem 4 zero-float certificates:
python3 -B -S verify_exact_certificates.py

# 5. Full symbolic (SymPy), 105-digit (mpmath), and randomized lemma verification:
python3 verify_all_math.py

# 6. Recompute Cayley-parameterized BFGS staircases (n = 2..8):
python3 compute_staircases.py

# 7. Extended Theorem 5 PSD staircases (n = 8..14 at p = 3/2, n = 8..12 at p = 4/3) & open-core diagnostics:
python3 investigate_open_core.py
```

## Files

- `mi20_subquadratic_lee_whitepaper.pdf` — Compiled Version 4 mathematical whitepaper
- `mi20_subquadratic_lee_whitepaper.tex` — Complete LaTeX source (compiles cleanly with `tectonic`, 0 overfull warnings)
- `fig1_staircase_cascade.pdf` / `fig1_staircase_cascade.png` — Figure 1 (dimensional step gains and eigenvalue cascade)
- `lean/` — Complete Lean 4.33.1 + Mathlib project (`lean-toolchain`, `lakefile.toml`, `lake-manifest.json`, `MI20.lean`, `MI20/AxiomAudit.lean`, and 11 proof modules totaling 13,770 lines, 40 audited theorems)
- `MI20_FormalProof.lean` — Standalone zero-dependency Lean 4 algebraic & certificate proof (1,004 lines)
- `verify_all_exact_certificates.py` — Zero-float pure-stdlib master verifier (Suites 1–4: Theorem 4, Theorem 11, Theorem 12, 4 tamper tests)
- `lower_record_certificates.json` — Zero-float $42\times 42$ world-record lower-bound certificates (Theorem 11, $p = 4/3$ and $p = 3/2$)
- `upper_bound_certificates.json` — Zero-float 4-corner Two-State Pinch convex-trapezoid upper-bound certificates (Theorem 12, $p = 4/3$ and $p = 3/2$)
- `verify_exact_certificates.py` — Zero-float pure-stdlib exact rational certificates for Theorem 4
- `verify_all_math.py` — SymPy symbolic + 105-digit `mpmath` + randomized lemma audit
- `compute_staircases.py` & `staircase_results.json` — Exact-gradient BFGS staircase optimizer ($n = 2,\dots,8$)
- `investigate_open_core.py` & `open_core_investigation.json` — Extended Theorem 5 PSD staircases ($n \le 14$) & open-core diagnostics
- `make_figure.py` — Script reproducing Figure 1
