# No Finite-Dimensional Extremizer for Subquadratic Lee Constants (Problem MI-20) — Version 5

**Author:** Marcio Díaz ([Space Research AI](https://spaceresearch.ai), `marcio.diaz@gmail.com`)  
**Date:** November 28, 2026  
**Target:** Open Problem **MI-20** (*Sharp subquadratic Lee constants for sums of matrices*) in [OpenProblemsInNLA](https://github.com/ajt60gaibb/OpenProblemsInNLA/blob/main/matrix-inequalities-and-norms/MI-20/README.md)  
**MSC 2020:** `15A60, 47B10, 47A30, 90C22, 68V20`  
**Zenodo Version 5 Record:** DOI [`10.5281/zenodo.24621394`](https://doi.org/10.5281/zenodo.24621394) (Concept DOI [`10.5281/zenodo.24591860`](https://doi.org/10.5281/zenodo.24591860); prior versions: V1 `10.5281/zenodo.24591861` archived in upstream `OpenProblemsInNLA` PR #397, V3 `10.5281/zenodo.24608035`, V4 `10.5281/zenodo.24612832`)

## Scope and Status

This **Version 5** publication-grade release expands our structural, variational, integrable-operator, and certified-computational theory for Problem **MI-20** (**Theorems 1–22**), paired with:
1. A complete **13-module Lean 4.33.1 + Mathlib** formalization (**23,947 lines across 15 `.lean` files, 73 audited top-level theorems** — 40 from V4 plus 23 in `MI20/V5_NewTheorems.lean` [5,445 lines] plus 10 in `MI20/V5_BlitzTheorems.lean` [4,683 lines]; `lake build`, 3,040 jobs — **zero `sorry`, zero compiler warnings, zero info hints, standard axioms `[propext, Classical.choice, Quot.sound]` only**) plus a standalone zero-dependency companion Lean proof (`MI20_FormalProof.lean`, 1,004 lines).
2. A **100% zero-floating-point, zero-external-dependency** master certificate verifier (`python3 -B -S verify_all_exact_certificates.py`, Python 3 stdlib only) checking **Suites 1–6** in **84.9 seconds** (Suites 1–4 in `0.3s`, Suite 5 in `84.1s`, Suite 6 in `0.50s`) — covering Theorem 4, Theorem 11, Theorem 12, four new **unconditional continuous-interval zero-float Bernstein multi-summand world records** (`multisummand_interval_certs_v5/`), and **full-V4-enclosure non-compact top-band exact splitting** (`top_band_gap_certs_v5/`).
3. Two standalone pure-`mpmath` BCH verifiers: `verify_bch_theorems_iv.py` (35-digit `mpmath.iv`, `11.0s`, strict outward interval rounding) certifying Theorem 21's universal a priori norm cap $\|V\|_{\mathrm{op}} \le 13.412$ and sharp unconditional record **$K_2^{\mathrm{BCH}} < 0.3145$** (**348.4× larger breach** of V4 Theorem 10 than Theorem 19(b)), and `verify_bch_closed_form.py` (50-digit `mpmath`, `<1s`) certifying Theorem 19(b)'s Furuta-free closed-form breach $K_2^{\mathrm{BCH}} < 0.31722794 < 0.317235793549\dots$.

Problem **MI-20** asks for the exact closed-form value of $C_p(m) = C_{p,m}(\infty)$ for all $1 < p < 2$ and $m \ge 2$, and therefore **remains Open**.

### Main Results — Version 1–4 Backbone (Theorems 1–13)

- **Theorem 1** *(Lean 4 verified)*: Strict infinite-dimensional hierarchy $1 = C_{p,m}(1) < C_{p,m}(2) < \dots < C_{p,m}(n) < C_{p,m}(n+1) < \dots < C_{p,m}(\infty)$ for every $1 < p < 2$ and $m \ge 2$ over both $\mathbb{C}$ and $\mathbb{R}$, plus **Corollary 1** transferring the strict hierarchy to concave-function Lee constants via Xing Li's Theorem 1.1 (`arXiv:2608.25989`).
- **Theorem 2 & Theorem 8**: Infinite-rank and proper co-isometry obstruction on separable Hilbert spaces $\mathcal{H}$: every attaining tuple in $(\mathcal{S}_p(\mathcal{H}))^m$ must have every $A_k$ of infinite rank, $\ker(S) \cap \overline{\operatorname{ran}(H)} = \{0\}$ unconditionally, onto-isometric polar factors $U_k U_k^* = I_{\overline{\operatorname{ran}(H)}}$, and $0 \in \sigma(H^{-1/2}|A_k|H^{-1/2})$ for every $k$.
- **Theorem 3** *(Lean 4 verified for $1 < p < 2$ and $p = 3/2$)*: Universal $2\times 2$ collapse $C_{p,m}(2) = C_{p,m}^{\mathbb{R}}(2) = C_{p,2}(2)$ for all $m \ge 2$ and $p > 1$, with exact algebraic evaluations at $p = 3/2$ and $p = 4/3$.
- **Theorem 4** *(Lean 4 verified at $p = 3/2$; zero-float Suite 1 across $p \in \{3/2, 4/3, 5/4\}$)*: Explicit small-integer $2\times 3$ witnesses strictly surpassing $C_{p,m}(2)$.
- **Proposition 5** *(Lean 4 verified)*: Exact $p = 2$ phase-transition mechanism showing that for every $p \ge 2$, every finite-dimensional global maximizer must satisfy $\ker(S) \cap \operatorname{ran}(H) \neq \{0\}$.
- **Same-Dimension Lemma 2$'$ & Theorem 5** *(Lean 4 verified)*: Unitary-free exact PSD-splitting and POVM infimum reformulations of $(C_{p,m}(n))^{-p}$ at fixed finite dimension $n$, plus the $m = 2$ orthogonal-projection corollary.
- **Theorem 6** *(Lean 4 verified anchored at $p_0 = 1$, including $p_1 = 2$)*: Complex-interpolation log-convexity of $1/p \mapsto \log C_{p,m}(n)$ via Hadamard's three-lines theorem (attributing the $n = \infty$ argument to Sidney Holden, Sept. 13, 2026, §6, and extending/formalizing it at every fixed $n \ge 1$).
- **Theorem 7 & Proposition 8**: Concentration-compactness dichotomy in $(\mathcal{S}_p(\ell^2))^m$ ruling out mass splitting; exact two-term quadratic asymptotic law $C_{p,m}(2) = 1 + c_2(p-1)^2 - c_2(p-1)^3 + O((p-1)^4)$ as $p \to 1^+$.
- **Theorem 9** *(Lean 4 verified)*: **Universal Commutator Theorem** $[D, G_j^\kappa - D G_j^{\kappa-1} D] = 0$ on Holden's positive power system, **Power-Variance Lemma**, and **Top-Eigenspace Spectral Dichotomy** on $E_{\max} = \ker(D - d_{\max}I)$.
- **Theorems 10, 10A, 10B, 10C** *(all Lean 4 verified)*: Four-tier pure-algebraic universal upper-bound hierarchy for all $1 < p < 2$ and $m \ge 2$: dimension-free quadratic log bound $\ln C_{p,m}(\infty) \le \frac{m^2-1}{2p^2}(p-1)^2$ and Lambert-$W$ constant $K_m$; 1-line bound exact in the Frobenius limit $p \to 2^-$ recovering $C_{2,m} = \sqrt{(1+\sqrt{m})/2}$; coupled two-function bound proving the $C^\infty$-flat super-exponential collapse law $0 < C_{p,2}(\infty) - C_{p,2}(2) = O\bigl((1+\sqrt{2})^{-\frac{2(p-1)}{2-p}}\bigr)$ (pinning $C_{1.95,2}(\infty)$ to 14 digits, $C_{1.90,2}(\infty)$ to 10 digits, beating Holden by $471\times$ at $p = 7/4$); and 2-line pure-algebraic Bessel bound at $p = 4/3$ for all $m \ge 2$.
- **Theorem 11 & Theorem 12** *(zero-float Suites 2–3)*: Self-similar infinite-tree world-record lower bounds ($C_{4/3,2}(\infty) > 1.0183715755$, $C_{3/2,2}(\infty) > 1.03643716806$) and Two-State Pinch convex-trapezoid upper bounds ($C_{4/3,2}(\infty) \le (21511/20000)^{1/4} \approx 1.0183748167$, **52.1× tighter** than Holden; $C_{3/2,2}(\infty) \le (890677/800000)^{1/3} \approx 1.0364382131$, **7,795× tighter** than Holden, gap $1.05\times 10^{-6}$).
- **Theorem 13**: Exact $p \to 1^+$ Baker–Campbell–Hausdorff Lie–Trotter operator limit $\operatorname{Dexp}_{-M_j}[U_j^2] = 4a_L e^{-M_j} - 2\Phi_{\lim,j}$, hyperbolic eigenbasis identities, and sharp $\mathcal{S}_p$-summability criterion $(m-1)\sum_{i=2}^s d_i^{2\kappa} < 1$.

### Main Results — Version 5 Breakthroughs (Theorems 14–22)

- **Theorem 14** *(NEW in v5; finite-dim core Lean 4 verified)*: **Quantitative Power-Variance Lemma** $\operatorname{Var}(Y^\alpha) \ge y_+(\mu)^{2(\alpha-1)}\operatorname{Var}(Y)$, **Universal Spectral-Gap Operator Inequality** $\Phi \preceq D^\kappa(I - D)$ (with infinite-dimensional Weyl-sequence proof avoiding $D^{-1/2}$ inversion via Holden's $H \preceq h_+ D$), **exact rational 2-vector rank-1 spectral-gap certificates** ($d_v < 4/17$ at $\mu = 0$ and $d_v < 20/73$ across $[-0.049, +0.1616]$ at $p = 4/3$, Lean 4 verified; $p = 3/2$ rational $LDL^\top$ certificates forbidding $(0.8225, 1]$), **Action-Ray Convexity** $g''(t) > 0$ for all $6/5 \le p < 2$ and all integer $\kappa \ge 2$ (Lean 4 verified at $p = 4/3, 3/2$), and **algebraic $2\times 2$ Negative Trace Drift** for all $4/3 \le p < 2$ (Lean 4 verified at $p = 4/3$).
- **Theorem 15** *(NEW in v5; $p \in \{4/3, 3/2\}$ Bogomolny, cubic & pinching Lean 4 verified)*: Exact **Action Functional** $\mathcal{S}_\Lambda(D,H)$ and coordinate-free **Sensitivity Identity**, **Universal Vacuum Positivity** $\mathcal{W}_\Lambda(D,H) \ge 0$ (equality iff $H = h_+ D$) and upper flux-trace inequality $\operatorname{Tr}(\Phi) \le \sigma_+(\Lambda)\operatorname{Tr}(D^{2\kappa})$ for all $1 < p \le 2$, exact 3-term **$p = 4/3$ Bogomolny/SOS identity**, 1-line **vacuum-defect cubic identity** $4\mathcal{W}_\Lambda = \operatorname{Tr}(Y^{3/2}((2+h_+)D+H)Y^{3/2})$, degree-4 pinching decomposition, and exact 4-term rational **$p = 3/2$ Bogomolny/SOS identity** and degree-6 pinching decomposition.
- **Theorem 16** *(NEW in v5; pencil factorizations, Lemma 0 & $\rho_{2\kappa} < 1/2$ Lean 4 verified)*: **Exact 12-Line Spectral-Pencil Trace-Class Theorem** at $p = 4/3$ and skew-balanced companion matrix at $p = 3/2$ (valid for ALL $\dim V_- \ge 0$, ALL $m \ge 2$, zero SDP) proving $\operatorname{Tr}(P_+ D) < \frac{1}{h_+^2+h_+-1}\operatorname{Tr}(P_- D)$, uniform $\mathcal{S}_p$-branching contraction $\rho_{2\kappa}(s) < 1/2$, unconditional Negative Trace Drift, **unconditional $(\mathcal{S}_p(\ell^2))^m$ attainment of $\Lambda_{\mathrm{tree}}(\infty)$** (proving **Open Piece 1 $\implies$ Open Piece 2** at $p \in \{4/3, 3/2\}$ for all $m \ge 2$), global root-mass control ($< 3.247$ at $p = 4/3$, $< 2.439$ at $p = 3/2$), all-integer-$\kappa$ odd power-sum identities, and **Single-Root GNS Limit + Exact Polar Reconstruction** + all-$p$ $s \to \infty$ reduction.
- **Theorem 17** *(NEW in v5; Grassmann bound & reduction Lean 4 verified; zero-float Suite 5)*: **Single-Block Master Trace Reduction** via a 3-line Grassmann codimension trace proof (valid for arbitrary non-commuting $\Phi_j$ on degenerate $D$) and **four unconditional continuous-interval zero-float Bernstein multi-summand world records** (`multisummand_interval_certs_v5/`, `0/1` exact rational residuals, exact rational Rump–Gershgorin PD, verified in pure stdlib Python):
  - $C_{4/3,3}(\infty) \le \mathbf{1.0320685149}$ (**4.26× tighter** than V4 Thm 10C `1.032735`; tree `1.0318638497`),
  - $C_{4/3,4}(\infty) \le \mathbf{1.0430768362}$ (**4.06× tighter** than V4 Thm 10C `1.043885`; tree `1.0428126294`),
  - $C_{3/2,3}(\infty) \le \mathbf{1.0633400433}$ (**5.91× tighter** than V4 Thm 10B `1.064447`; tree `1.0631145010`),
  - $C_{3/2,4}(\infty) \le \mathbf{1.0850902727}$ (**4.36× tighter** than V4 Thm 10B `1.086336`; tree `1.0847191393`).
- **Theorem 18** *(NEW in v5)*: **Exact Universal Hirota $\tau$-Function Soliton** on $L^2(\mathbb{R})$ for all real $1 < p < 2$ and BCH, closed-form stretched-exponential eigenvalue decay law $\beta(\kappa,\Lambda) = \sqrt{\frac{\pi\gamma}{2(\pi/\gamma-\kappa)}}$, 55-digit benchmarks (**17 digits** at $p = 4/3$, **22 digits** at $p = 3/2$, **13 digits** for BCH), and strict false-positive-free negative PSLQ transcendence evidence across 5 primary and 12 derived constants.
- **Theorem 19** *(NEW in v5; 5th Moment Identity Lean 4 verified; 50-digit `verify_bch_closed_form.py`)*: **5th Universal Quadratic Moment Identity** $\mathbb{E}_v[Z^{2\kappa-1}q(Z)] = \Lambda\mathbb{E}_v[X^{\kappa-1}q(1+X)]$ ($\deg q \le 2$) tightening Regime II ($1 < p < 4/3$, e.g. $C_{5/4,2}(\infty) \le 1.0125295904$, **2.55× tighter** than Holden), AND a **zero-SDP, zero-grid, zero-Furuta closed-form operator proof** strictly breaching V4's Lambert-$W$ BCH barrier across all dimensions $n \le \infty$: $K_2^{\mathrm{BCH}} < 0.31722794 < 0.317235793549\dots = K_2^{\mathrm{Thm10}}$.
- **Theorem 20** *(NEW in v5; core algebraic theorems Lean 4 verified in `MI20/V5_BlitzTheorems.lean`)*: **Complete elementary analytic $2\times 2$ Master Trace proofs** across $p = 4/3$, $p = 3/2$, and the $p \to 1^+$ BCH limit for **all $m \ge 2$**; the **Third-Root Hyperbolic Spectral Pencil** ($c_0 = -(3+h_++h_-) < -4$) yielding the universal harmonic-mean trace bound $\operatorname{Tr}(D^2 H) > \frac{h_+ h_-}{h_+ + h_-}\operatorname{Tr}(D^3)$ and a zero-float 2-piece deg-28 integer proof of the **4× tighter $\mathcal{S}_{4/3}$ tree contraction $\rho_4(s) < 1/8$** (in fact $< 0.1157$); **Universal $\Phi \succeq 0$ Rigidity** for both eigenvectors and bounded-operator Weyl sequences; exact $2\times 2$ Hessian inertia $(2-, 1+)$ and determinant $\det(L_H|_{\mathbb{S}^2}) = 2b^2\Lambda(3S^2 - 2\Lambda r)(1-r)^2 > 0$; zero-CQ Fritz-John O1 concavity reduction; and strict pinching second-variation positivity.
- **Theorem 21** *(NEW in v5; 35-digit `mpmath.iv` certified in `verify_bch_theorems_iv.py`)*: Exact **BCH Bogomolny SOS identity** $\mathcal{W}_{\mathrm{BCH}} \ge 0$ (all Hermitian $R, U$), Grassmann BCH Master Trace Reduction (all $m \ge 2$), and **Positive-Residue Hirota-Pole UCP Map** $\widetilde{\mathcal{T}}[V^2] = 2(1+t_+) V$ ($\tilde{\rho}(\omega) > 0$); **Universal BCH A Priori Operator Norm Cap** $\|V\|_{\mathrm{op}} \le 13.412$ uniformly on $K_2 \in [0, 0.3172358]$ ($\le 11.390$ at $0.3172358$, $\le 10.619$ at $K_2^{\mathrm{tree}}(\infty)$) eliminating unbounded $U$-rays; and **sharp unconditional analytic record** across all $n \le \infty$:
  $$K_2^{\mathrm{BCH}} < \mathbf{0.3145} \qquad \bigl(\mathbf{348.4\times} \text{ larger breach of V4 Theorem 10 than Theorem 19(b)}\bigr).$$
- **Theorem 22** *(NEW in v5; Euler–Betti & scalar Hessian signs Lean 4 verified; zero-float Suite 6)*: Exact **Second-Order Sylvester Inertia Law** ($\sum_j n_+(Q_{\mathrm{loc}}^{(j)}) - 1 \le \frac{k(k+1)}{2}$ / $k^2$, plus $\rho$-odd subspace law) and **$p = 4/3$ $I - T_j$ spectral-clustering trace law** forbidding exponentially decaying spectra; exact **$m = 2$ Topological Euler–Betti Root Identity** $(R-1)+\beta_1(G) = Z + \sum_{B\notin\mathcal{Q}^+}(\operatorname{rank}(P_B^-)-1)$; **unconditional zero-float full-V4-enclosure non-compact top-band exact splitting** $P_{\mathrm{top}} = P_1 \oplus P_2$ ($H_j P_j = h_+ D P_j$, Suite 6); and **explicit irreducible $\mathbb{Z}/2N\mathbb{Z}$-ring & $\mathbb{Z}$-lattice total-vanishing counterexamples** proving first-order Holden equations + irreducibility + $|\phi| \le \sigma_+$ cannot rule out total vanishing, paired with universal second-order refutation $n_+(H_{\mathrm{full}}|_{\mathbb{S}^{6N}}) \ge (N+1)^2 \ge 4$ ($\rho$-odd) and $\ge 2N^2 + N - 1 \ge 2$ (global) for all $N \ge 1$.

## Reproduction Commands

```bash
# 1. Full 13-module Lean 4.33.1 + Mathlib build & 73-theorem axiom audit (0 sorry, 0 warnings):
cd lean && lake build && lake env lean MI20/AxiomAudit.lean

# 2. Standalone zero-dependency Lean 4 certificate check:
lean MI20_FormalProof.lean

# 3. 100% zero-float master certificate verifier (Python 3 stdlib ONLY; Suites 1-6, ~85s):
python3 -B -S verify_all_exact_certificates.py

# 4. 35-digit mpmath.iv BCH norm-cap & sharp record verifier (Theorem 21, ~11s):
uv run --with mpmath python3 verify_bch_theorems_iv.py

# 5. 50-digit Furuta-free closed-form BCH Lambert-W breach verifier (Theorem 19, <1s):
uv run --with mpmath python3 verify_bch_closed_form.py

# 6. Individual Theorem 4 zero-float certificates:
python3 -B -S verify_exact_certificates.py

# 7. Full symbolic (SymPy), 105-digit (mpmath), and randomized lemma verification:
python3 verify_all_math.py

# 8. Recompute Cayley-parameterized BFGS staircases (n = 2..8):
python3 compute_staircases.py

# 9. Extended Theorem 5 PSD staircases (n = 8..14 at p = 3/2, n = 8..12 at p = 4/3) & open-core diagnostics:
python3 investigate_open_core.py
```

## Files

- `mi20_subquadratic_lee_whitepaper.pdf` — Compiled Version 5 research article (zero errors, zero overfull hboxes, zero badness-10000 boxes, zero undefined references)
- `mi20_subquadratic_lee_whitepaper.tex` — Complete LaTeX source (compiles cleanly with `tectonic`)
- `fig1_staircase_cascade.pdf` / `fig1_staircase_cascade.png` — Figure 1 (dimensional step gains and eigenvalue cascade)
- `lean/` — Complete Lean 4.33.1 + Mathlib project (`lean-toolchain`, `lakefile.toml`, `lake-manifest.json`, `MI20.lean`, `MI20/AxiomAudit.lean`, and 13 proof modules including `MI20/V5_NewTheorems.lean` [5,445 lines] and `MI20/V5_BlitzTheorems.lean` [4,683 lines], totaling 23,947 lines, **73 audited theorems**, 0 `sorry`, 0 warnings)
- `MI20_FormalProof.lean` — Standalone zero-dependency Lean 4 algebraic & certificate proof (1,004 lines)
- `verify_all_exact_certificates.py` — Zero-float pure-stdlib master verifier (**Suites 1–6** in `84.9s`: Theorem 4, Theorem 11, Theorem 12, tamper tests, Theorem 17 continuous-interval Bernstein multi-summand records, and Theorem 22(c) full-V4-enclosure top-band exact splitting)
- `multisummand_interval_certs_v5/` — Four exact rational continuous-interval Bernstein zero-float certificates (`interval_qcert_{p43_m3_d5,p43_m4_d5,p32_m3_d7,p32_m4_d7}.json.gz`, 8.0 MB total, 28 contiguous subintervals, `0/1` residuals)
- `top_band_gap_certs_v5/` — Exact rational interval patches (`p32_iv_patches.json`, 29 KB, 92 Krawczyk/centered-residual patches) for Theorem 22(c) / Suite 6
- `verify_bch_theorems_iv.py` — 35-digit pure-`mpmath.iv` verifier (`11.0s`) for Theorem 21(b)–(c) ($\|V\|_{\mathrm{op}} \le 13.412$ and $K_2^{\mathrm{BCH}} < 0.3145$)
- `verify_bch_closed_form.py` — 50-digit `mpmath` verifier (`<1s`) for Theorem 19(b)'s Furuta-free breach $K_2^{\mathrm{BCH}} < 0.31722794 < K_2^{\mathrm{Thm10}}$
- `lower_record_certificates.json` — Zero-float $42\times 42$ world-record lower-bound certificates (Theorem 11, $p = 4/3$ and $p = 3/2$)
- `upper_bound_certificates.json` — Zero-float 4-corner Two-State Pinch convex-trapezoid upper-bound certificates (Theorem 12, $p = 4/3$ and $p = 3/2$)
- `verify_exact_certificates.py` — Zero-float pure-stdlib exact rational certificates for Theorem 4
- `verify_all_math.py` — SymPy symbolic + 105-digit `mpmath` + randomized lemma audit
- `compute_staircases.py` & `staircase_results.json` — Exact-gradient BFGS staircase optimizer ($n = 2,\dots,8$)
- `investigate_open_core.py` & `open_core_investigation.json` — Extended Theorem 5 PSD staircases ($n \le 14$) & open-core diagnostics
- `make_figure.py` — Script reproducing Figure 1
