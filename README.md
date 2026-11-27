# No Finite-Dimensional Extremizer for Subquadratic Lee Constants (Problem MI-20) — Version 3

**Author:** Marcio Díaz ([Space Research AI](https://spaceresearch.ai), `marcio.diaz@gmail.com`)  
**Date:** November 27, 2026  
**Target:** Open Problem **MI-20** (*Sharp subquadratic Lee constants for sums of matrices*) in [OpenProblemsInNLA](https://github.com/ajt60gaibb/OpenProblemsInNLA/blob/main/matrix-inequalities-and-norms/MI-20/README.md)  
**Zenodo Version 3 Record:** DOI [`10.5281/zenodo.24608035`](https://doi.org/10.5281/zenodo.24608035) (Concept DOI [`10.5281/zenodo.24591860`](https://doi.org/10.5281/zenodo.24591860); Version 1 DOI `10.5281/zenodo.24591861` archived in upstream `OpenProblemsInNLA` PR #397)

## Scope and Status

This Version 3 release delivers a comprehensive structural and quantitative breakthrough on Problem **MI-20**, paired with:
1. A complete **10-module Lean 4.33.1 + Mathlib** formalization (**12,206 lines, 28 audited top-level theorems, zero `sorry`, zero compiler warnings, standard axioms `[propext, Classical.choice, Quot.sound]` only**) plus a standalone zero-dependency companion Lean proof (`MI20_FormalProof.lean`, 1,004 lines).
2. A **100% zero-floating-point, zero-external-dependency** master certificate verifier (`python3 -B -S verify_all_exact_certificates.py`, stdlib only) checking all exact rational lower and upper certificates in under one second.

### Main Results (Theorems 1–12)

- **Theorem 1** *(Lean 4 verified)*: Strict infinite-dimensional hierarchy $1 = C_{p,m}(1) < C_{p,m}(2) < \dots < C_{p,m}(n) < C_{p,m}(n+1) < \dots < C_{p,m}(\infty)$ for every $1 < p < 2$ and $m \ge 2$ over both $\mathbb{C}$ and $\mathbb{R}$, plus **Corollary 1** transferring the strict hierarchy to concave-function Lee constants via Xing Li's Theorem 1.1 (`arXiv:2608.25989`).
- **Theorem 2 & Theorem 8**: Infinite-rank and proper co-isometry obstruction on separable Hilbert spaces $\mathcal{H}$: every attaining tuple in $(\mathcal{S}_p(\mathcal{H}))^m$ must have every $A_k$ of infinite rank, $\ker(S) \cap \overline{\operatorname{ran}(H)} = \{0\}$ unconditionally, onto-isometric polar factors $U_k U_k^* = I_{\overline{\operatorname{ran}(H)}}$, and $0 \in \sigma(H^{-1/2}|A_k|H^{-1/2})$ for every $k$.
- **Theorem 3** *(Lean 4 verified for $1 < p < 2$ and $p = 3/2$)*: Universal $2\times 2$ collapse $C_{p,m}(2) = C_{p,m}^{\mathbb{R}}(2) = C_{p,2}(2)$ for all $m \ge 2$ and $p > 1$, with exact algebraic evaluations at $p = 3/2$ and $p = 4/3$.
- **Theorem 4** *(Lean 4 verified at $p = 3/2$; zero-float Python certified across $p \in \{3/2, 4/3, 5/4\}$)*: Explicit small-integer $2\times 3$ witnesses strictly surpassing $C_{p,m}(2)$.
- **Proposition 5** *(Lean 4 verified)*: Exact $p = 2$ phase-transition mechanism showing that for every $p \ge 2$, every finite-dimensional global maximizer must satisfy $\ker(S) \cap \operatorname{ran}(H) \neq \{0\}$.
- **Same-Dimension Lemma 2$'$ & Theorem 5** *(Lean 4 verified)*: Unitary-free exact PSD-splitting and POVM infimum reformulations of $(C_{p,m}(n))^{-p}$ at fixed finite dimension $n$, plus the $m = 2$ orthogonal-projection corollary.
- **Theorem 6** *(Lean 4 verified anchored at $p_0 = 1$, including $p_1 = 2$)*: Complex-interpolation log-convexity of $1/p \mapsto \log C_{p,m}(n)$ via Hadamard's three-lines theorem (attributing the $n = \infty$ argument to Sidney Holden, Sept. 13, 2026, §6, and extending/formalizing it at every fixed $n \ge 1$).
- **Theorem 7 & Proposition 8**: Concentration-compactness dichotomy in $(\mathcal{S}_p(\ell^2))^m$ ruling out mass splitting; exact two-term quadratic asymptotic law $C_{p,m}(2) = 1 + c_2(p-1)^2 - c_2(p-1)^3 + O((p-1)^4)$ as $p \to 1^+$.
- **Theorem 9** *(NEW in v3, Lean 4 verified)*: **Universal Commutator Theorem** $[D, G_j^\kappa - D G_j^{\kappa-1} D] = 0$ on Holden's positive power system, **Power-Variance Lemma** ($\mathbb{E}[X^\alpha] \ge \mathbb{E}[X] \implies \operatorname{Var}(X^\alpha) \ge \operatorname{Var}(X)$), and **Top-Eigenspace Spectral Dichotomy** on $E_{\max} = \ker(D - d_{\max}I)$.
- **Theorem 10** *(NEW in v3, Lean 4 verified — solves Open Question 2)*: **Universal Pure-Algebraic Upper Bound** $\sigma_+(\Lambda) \le (m-1)\frac{(\kappa-1)^{\kappa-1}}{\kappa^\kappa}$ for ALL $1 < p < 2$ and ALL $m \ge 2$, giving closed-form radical caps $\Lambda \le \frac{13+16\sqrt{2}}{4} < 891/100$ ($p = 4/3, m = 2$) and $\Lambda \le \frac{49\sqrt{3}}{18} < 472/100$ ($p = 3/2, m = 2$), the **first dimension-free non-asymptotic quadratic bound** $\ln C_{p,m}(\infty) \le \frac{m^2-1}{2p^2}(p-1)^2$, and the sharp Lambert-$W$ asymptotic constant $K_m = \frac{c_m^2+2c_m}{2}$ ($c_m = W_0((m-1)/e)$, $K_2 \approx 0.317236$, beating Holden across $1 < p \le 1.22$ by up to **$230\times$** without computer assistance).
- **Theorem 11** *(NEW in v3, zero-float certified)*: Explicit **self-similar infinite-tree extremizers** on $\ell^2(\mathcal{T}_s)$ ($\sum d_i < 1$) yielding zero-float certified $42\times 42$ world-record lower bounds (`lower_record_certificates.json`):
  - $C_{4/3,2}(\infty) > 1.0183715755$ *(strictly exceeding Holden's `1.018371575`)*,
  - $C_{3/2,2}(\infty) > 1.03643716806$ *(strictly exceeding our v2 $n = 14$ PSD `1.036437168055`)*.
- **Theorem 12** *(NEW in v3, zero-float certified)*: Unconditional **Two-State Pinch 2-letter reduction** with exact rational $LDL^\top$ 4-corner SOS certificates (`upper_bound_certificates.json`) starting purely from Theorem 10's Lean-verified caps:
  - $C_{4/3,2}(\infty) \le (17209/16000)^{1/4} \approx 1.0183777756$ *(**27.2× tighter** than Holden's 184-identity bound `1.0185404735`, using only 8–14 moment variables)*,
  - $C_{3/2,2}(\infty) \le (5567/5000)^{1/3} \approx 1.0364548918$ *(**459× tighter** than Holden's interpolated bound `1.0445834539`)*.
  - Combined with Theorems 6 and 10, this strictly improves the best known certified upper bound on $C_{p,2}(\infty)$ for **every** $p \in (1, 2)$.

Problem **MI-20** asks for the exact closed-form value of $C_p(m) = C_{p,m}(\infty)$ for all $1 < p < 2$ and $m \ge 2$, and therefore **remains Open**.

## Reproduction Commands

```bash
# 1. Full 10-module Lean 4.33.1 + Mathlib build & 28-theorem axiom audit (0 sorry, 0 warnings):
cd lean && lake build && lake env lean MI20/AxiomAudit.lean

# 2. Standalone zero-dependency Lean 4 certificate check:
lean MI20_FormalProof.lean

# 3. 100% zero-float master certificate verifier (Python 3 stdlib ONLY; Suites 1-4: Thm 4, Thm 11, Thm 12, tamper tests):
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

- `mi20_subquadratic_lee_whitepaper.pdf` — Compiled Version 3 mathematical whitepaper (26 pages)
- `mi20_subquadratic_lee_whitepaper.tex` — Complete LaTeX source (compiles cleanly with `tectonic`, 0 overfull warnings)
- `fig1_staircase_cascade.pdf` / `fig1_staircase_cascade.png` — Figure 1 (dimensional step gains and eigenvalue cascade)
- `lean/` — Complete Lean 4.33.1 + Mathlib project (`lean-toolchain`, `lakefile.toml`, `lake-manifest.json`, `MI20.lean`, `MI20/AxiomAudit.lean`, and 10 proof modules totaling 12,206 lines, 28 audited theorems)
- `MI20_FormalProof.lean` — Standalone zero-dependency Lean 4 algebraic & certificate proof (1,004 lines)
- `verify_all_exact_certificates.py` — Zero-float pure-stdlib master verifier (Suites 1–4: Theorem 4, Theorem 11, Theorem 12, tamper tests)
- `lower_record_certificates.json` — Zero-float $42\times 42$ world-record lower-bound certificates (Theorem 11, $p = 4/3$ and $p = 3/2$)
- `upper_bound_certificates.json` — Zero-float 4-corner Two-State Pinch upper-bound certificates (Theorem 12, $p = 4/3$ and $p = 3/2$)
- `verify_exact_certificates.py` — Zero-float pure-stdlib exact rational certificates for Theorem 4
- `verify_all_math.py` — SymPy symbolic + 105-digit `mpmath` + randomized lemma audit
- `compute_staircases.py` & `staircase_results.json` — Exact-gradient BFGS staircase optimizer ($n = 2,\dots,8$)
- `investigate_open_core.py` & `open_core_investigation.json` — Extended Theorem 5 PSD staircases ($n \le 14$) & open-core diagnostics
- `make_figure.py` — Script reproducing Figure 1
