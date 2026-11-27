#!/usr/bin/env python3
"""
Deep numerical & structural investigation of MI-20's open core:
  1. Independent verification of Table 3 (Theorem 5 PSD formulation) up to n = 14 for p = 3/2, m = 2
     (and p = 4/3 up to n = 12 to compare with Holden's 1.018371575 bound).
  2. Open Question 1: Continuous-spectrum / Hardy-Toeplitz projection optimization on L^2(T)
     (smooth & discontinuous spectral densities f(theta)) to test Type II_1 candidates.
  3. Open Question 2: p -> 1+ asymptotic scaling of (C_{p,2}(n) - 1)/(p-1)^2 for n = 2..8
     and dual trace functional Tr(T^alpha H) / Tr(T) lower-bound behavior.
"""
import json
import time
import numpy as np
import scipy.optimize as opt

# =============================================================================
# Part 1: Exact-gradient PSD formulation (Theorem 5)
#   Minimize f(Z_1, ..., Z_m) = Tr((sum_k |W_k T^{-alpha}|)^p)
#   where W_k = Z_k Z_k^T, T = sum_k W_k + eps_reg*I, normalized to Tr(T) = 1.
#   Actually scale-invariant objective:
#     J(Z) = Tr(H^p) / Tr(T)  (since replacing Z -> c Z scales W -> c^2 W,
#            T -> c^2 T, W T^{-alpha} -> c^{2/p} W T^{-alpha}, H^p -> c^2 H^p!)
#   Wait: let's check homogeneity!
#     W_k -> s W_k, T -> s T => W_k T^{-alpha} -> s^{1-alpha} W_k T^{-alpha} = s^{1/p} W_k T^{-alpha}
#     => |W_k T^{-alpha}| -> s^{1/p} |W_k T^{-alpha}|
#     => Tr(H^p) -> s Tr(H^p)
#     => Tr(H^p) / Tr(T) is 0-homogeneous in (W_1, ..., W_m)!
#   And C = (Tr(T) / Tr(H^p))^(1/p)!
# =============================================================================

def sym_eig_power_grad(evals, evecs, power_fn, dpower_fn, G_out):
    """Frechet derivative of symmetric matrix function f(M) applied to adjoint G_out (symmetric)."""
    # In eigenbasis of M: D f(M)^*(G_out) has entries [f(lam_i)-f(lam_j)]/(lam_i-lam_j) * (V^T G_out V)_{ij}
    V = evecs
    G_eig = V.T @ G_out @ V
    f_e = power_fn(evals)
    df_e = dpower_fn(evals)
    diff_lam = evals[:, None] - evals[None, :]
    diff_f = f_e[:, None] - f_e[None, :]
    # Stable divided difference
    mask = np.abs(diff_lam) > 1e-11 * np.maximum(1.0, np.maximum(np.abs(evals[:, None]), np.abs(evals[None, :])))
    dd = np.where(mask, diff_f / np.where(mask, diff_lam, 1.0), 0.5 * (df_e[:, None] + df_e[None, :]))
    return V @ (dd * G_eig) @ V.T

def psd_obj_and_grad(params, p, m, n, ranks):
    alpha = 1.0 - 1.0 / p
    idx = 0
    Zs = []
    for k in range(m):
        sz = n * ranks[k]
        Zs.append(params[idx:idx+sz].reshape(n, ranks[k]))
        idx += sz
    Ws = [Z @ Z.T for Z in Zs]
    T = sum(Ws)
    T = 0.5 * (T + T.T)
    trT = float(np.trace(T))
    if trT <= 1e-30:
        return 0.0, np.zeros_like(params)

    eT, vT = np.linalg.eigh(T)
    min_eT = float(np.min(eT))
    if min_eT <= 1e-15 * trT:
        # tiny floor for numerical stability only if singular
        eT_safe = np.maximum(eT, 1e-15 * trT)
    else:
        eT_safe = eT

    T_ma = (vT * (eT_safe ** (-alpha))) @ vT.T
    T_ma = 0.5 * (T_ma + T_ma.T)

    # A_k = W_k T^{-alpha}, M_k = A_k^T A_k = T^{-alpha} W_k^2 T^{-alpha}
    # Better: compute thin SVD of B_k = Z_k^T T^{-alpha} (shape r_k x n)
    # Wait: A_k = Z_k (Z_k^T T^{-alpha}), so A_k^T A_k = T^{-alpha} Z_k (Z_k^T Z_k) Z_k^T T^{-alpha}
    # Let's compute exact |A_k| via SVD of A_k directly!
    As = [W @ T_ma for W in Ws]
    absAs = []
    svds = []
    for A in As:
        uA, sA, vtA = np.linalg.svd(A, full_matrices=True)
        absA = (vtA.T * sA) @ vtA
        absA = 0.5 * (absA + absA.T)
        absAs.append(absA)
        svds.append((uA, sA, vtA))

    H = sum(absAs)
    H = 0.5 * (H + H.T)
    eH, vH = np.linalg.eigh(H)
    eH_pos = np.maximum(eH, 0.0)
    trHp = float(np.sum(eH_pos ** p))
    if trHp <= 1e-30:
        return 0.0, np.zeros_like(params)

    # Maximize C = (trT / trHp)^(1/p)  <=>  minimize -C
    C = (trT / trHp) ** (1.0 / p)

    # Adjoint d(-C)/d(trT) = -(C / (p * trT)), d(-C)/d(trHp) = +(C / (p * trHp))
    d_trT = -C / (p * trT)
    d_trHp = C / (p * trHp)

    # d(-C)/dH = d_trHp * p * H^{p-1}
    eH_pm1 = np.where(eH_pos > 1e-30, eH_pos ** (p - 1.0), 0.0)
    dH = (d_trHp * p) * ((vH * eH_pm1) @ vH.T)
    dH = 0.5 * (dH + dH.T)

    # Backprop through absA_k = (A_k^T A_k)^{1/2} using exact Frechet derivative of |A|:
    # For A = U S V^T, |A| = V S V^T.
    # For symmetric G = dH, d/dA Tr(G |A|) = U * [(s_i + s_j)^+ ... ] wait:
    # Let M = A^T A = V S^2 V^T, |A| = M^{1/2}.
    # d Tr(G M^{1/2}) = Tr(F dM) where (V^T F V)_{ij} = (V^T G V)_{ij} / (s_i + s_j)  (0 if s_i+s_j=0)
    # Wait: dM = dA^T A + A^T dA, so Tr(F dM) = 2 Tr(A F dA^T) = Tr((2 A F)^T dA) => dA = 2 A F!
    # Check: (V^T (2 A F) ...): U (2 S * (V^T G V)_{ij} / (s_i + s_j)) V^T!
    # Wait: if s_i = 0, s_j > 0, (2 s_i / (s_i + s_j)) = 0, and if s_i > 0, s_j = 0, 2 s_i / s_i = 2!
    # Let's check for A = u v^T (rank 1, s_1 > 0, s_2 = 0):
    #   |A| = s_1 v_1 v_1^T. Perturb A -> A + dA: d(|A|) = v_1 (u_1^T dA v_1) v_1^T + ...
    #   Let's verify: (dA^T A + A^T dA)_{1j} = s_1 (u_1^T dA v_j) for j >= 2!
    #   Dividing by (s_1 + 0) = s_1 gives (u_1^T dA v_j), and Tr(G d|A|) gets 2 * G_{1j} (u_1^T dA v_j)
    #   so dA gets 2 * G_{1j} u_1 v_j^T = U * (2 s_1 / (s_1 + 0) * G_{1j}) * V^T! EXACT!!
    dT_ma = np.zeros((n, n))
    dWs = []
    for k in range(m):
        uA, sA, vtA = svds[k]
        G_eig = vtA @ dH @ vtA.T
        denom = sA[:, None] + sA[None, :]
        # factor = 2 * s_i / (s_i + s_j), set to 0 if denom == 0
        factor = np.where(denom > 1e-15 * max(sA[0], 1e-30), (2.0 * sA[:, None]) / np.where(denom > 1e-15 * max(sA[0], 1e-30), denom, 1.0), 0.0)
        dA = uA @ (factor * G_eig) @ vtA
        # A_k = W_k @ T_ma => dW_k = dA @ T_ma^T, dT_ma += W_k^T @ dA
        dW = dA @ T_ma
        dWs.append(0.5 * (dW + dW.T))
        dT_ma += Ws[k] @ dA

    dT_ma = 0.5 * (dT_ma + dT_ma.T)
    dT = sym_eig_power_grad(
        eT_safe, vT,
        lambda x: x ** (-alpha),
        lambda x: (-alpha) * (x ** (-alpha - 1.0)),
        dT_ma
    )
    dT += d_trT * np.eye(n)
    dT = 0.5 * (dT + dT.T)

    grad_parts = []
    for k in range(m):
        Mk = dWs[k] + dT
        grad_parts.append((2.0 * (Mk @ Zs[k])).ravel())

    return -C, np.concatenate(grad_parts)


def verify_psd_gradient():
    rng = np.random.default_rng(42)
    n, m, p = 4, 2, 1.5
    ranks = [2, 2]
    Z1 = rng.standard_normal((n, 2)) + np.eye(n, 2) * 1.5
    Z2 = rng.standard_normal((n, 2)) + np.vstack([np.zeros((2, 2)), np.eye(2) * 1.5])
    x = np.concatenate([Z1.ravel(), Z2.ravel()])
    f0, g0 = psd_obj_and_grad(x, p, m, n, ranks)
    for eps in [1e-5, 1e-6]:
        g_fd = np.zeros_like(x)
        for i in range(len(x)):
            xp = x.copy(); xp[i] += eps
            xm = x.copy(); xm[i] -= eps
            g_fd[i] = (psd_obj_and_grad(xp, p, m, n, ranks)[0] - psd_obj_and_grad(xm, p, m, n, ranks)[0]) / (2 * eps)
        rel_err = np.linalg.norm(g0 - g_fd) / np.linalg.norm(g_fd)
        print(f"[GRAD CHECK] PSD formulation (n={n}, p={p}, eps={eps:.0e}): rel_err = {rel_err:.3e}")
        if eps == 1e-5:
            assert rel_err < 1e-7, f"Gradient mismatch: {rel_err}"


def run_psd_staircase(p, label, even_ns, seed=101):
    rng = np.random.default_rng(seed)
    prev_Zs = None
    prev_n = 0
    results = []
    print(f"\n=== Theorem 5 PSD Staircase: p={label}, m=2 ===")
    for n in even_ns:
        r1 = (n + 1) // 2
        r2 = n // 2
        ranks = [r1, r2]
        inits = []
        if prev_Zs is not None:
            dn = n - prev_n
            for trial in range(10):
                scale = 10.0 ** (-2.0 - 0.5 * (trial % 5))
                new_Zs = []
                for k, rk in enumerate(ranks):
                    oldZ = prev_Zs[k]
                    Z = np.zeros((n, rk))
                    Z[:prev_n, :oldZ.shape[1]] = oldZ
                    if rk > oldZ.shape[1]:
                        Z[:, oldZ.shape[1]:] = rng.standard_normal((n, rk - oldZ.shape[1])) * scale
                    Z[prev_n:, :oldZ.shape[1]] = rng.standard_normal((dn, oldZ.shape[1])) * (scale * 0.1)
                    Z += rng.standard_normal((n, rk)) * (scale * 0.02)
                    new_Zs.append(Z)
                inits.append(np.concatenate([Z.ravel() for Z in new_Zs]))
        for _ in range(6 if n <= 8 else 3):
            inits.append(rng.standard_normal(sum(n * r for r in ranks)) * 0.5)

        best_C = 0.0
        best_x = None
        for x0 in inits:
            res = opt.minimize(
                psd_obj_and_grad, x0, args=(p, 2, n, ranks),
                jac=True, method='BFGS', options={'gtol': 1e-13, 'maxiter': 5000}
            )
            if -res.fun > best_C:
                best_C = -res.fun
                best_x = res.x

        # Unpack and inspect spectrum of T (normalized to Tr(T) = 1)
        idx = 0
        Zs = []
        for rk in ranks:
            Zs.append(best_x[idx:idx+n*rk].reshape(n, rk))
            idx += n * rk
        Ws = [Z @ Z.T for Z in Zs]
        T = sum(Ws)
        trT = np.trace(T)
        Zs = [Z / np.sqrt(trT) for Z in Zs]
        Ws = [W / trT for W in Ws]
        T = T / trT
        eT = np.sort(np.maximum(np.linalg.eigvalsh(T), 0.0))[::-1]
        # Check exact projection property X1^2 = X1
        T_inv_half = np.linalg.eigh(T)
        vals, vecs = T_inv_half
        Tmh = (vecs * (np.maximum(vals, 1e-16) ** (-0.5))) @ vecs.T
        X1 = Tmh @ Ws[0] @ Tmh
        proj_err = float(np.linalg.norm(X1 @ X1 - X1))
        # Also compute dual trace Tr(T^alpha H)
        alpha = 1.0 - 1.0 / p
        T_ma = (vecs * (np.maximum(vals, 1e-16) ** (-alpha))) @ vecs.T
        T_a = (vecs * (np.maximum(vals, 1e-16) ** alpha)) @ vecs.T
        absAs = []
        for W in Ws:
            _, sA, vtA = np.linalg.svd(W @ T_ma, full_matrices=True)
            absAs.append((vtA.T * sA) @ vtA)
        H = sum(absAs)
        dual_tr = float(np.trace(T_a @ H))
        normHp = float(np.sum(np.maximum(np.linalg.eigvalsh(H), 0.0) ** p) ** (1.0 / p))
        C_exact = 1.0 / normHp
        delta = C_exact - (results[-1]["C"] if results else 1.0)
        results.append({
            "n": n, "ranks": ranks, "C": C_exact, "delta": delta,
            "top_lam_T": float(eT[0]), "min_lam_T": float(eT[-1]),
            "proj_err": proj_err, "dual_tr": dual_tr, "inv_dual_tr": 1.0 / dual_tr,
            "eT": [float(v) for v in eT],
        })
        print(f"n={n:2d} ranks={ranks}: C={C_exact:.15f}  d={delta:+.3e}  lam1(T)={eT[0]:.6f}  lam_n(T)={eT[-1]:.2e}  ||X1^2-X1||={proj_err:.1e}  1/Tr(T^a H)={1/dual_tr:.10f}")
        prev_Zs = Zs
        prev_n = n
    return results


# =============================================================================
# Part 2: Open Question 1 — Continuous-spectrum Hardy/Toeplitz projection test
#   On L^2(T) truncated to N Fourier modes:
#   T is multiplication by f(theta) > 0 (a positive Toeplitz operator in Fourier basis,
#   or diagonal in theta grid while X_1 = Hardy projection P_+ = FFT^{-1} 1_{k>=0} FFT!).
#   Wait: in theta grid of size N (even), T = diag(f_0, ..., f_{N-1}) with sum f_j = 1,
#   and P_+ is the EXACT orthogonal projection onto frequencies 0 <= k < N/2!
# =============================================================================

def hardy_ratio(log_f, p, N):
    f = np.exp(log_f - np.max(log_f))
    f = f / np.sum(f)
    alpha = 1.0 - 1.0 / p
    # P_+ in theta-basis: F^* diag(1_{k < N/2}) F
    idx = np.arange(N)
    # Unit DFT matrix U_{kj} = exp(-2pi i k j / N) / sqrt(N)
    U = np.fft.fft(np.eye(N)) / np.sqrt(N)
    mask = np.zeros(N)
    mask[:N // 2] = 1.0
    P1 = U.conj().T @ (mask[:, None] * U)
    P2 = np.eye(N) - P1
    t_half = np.sqrt(f)
    t_rem = f ** (1.0 / p - 0.5)
    A1 = (t_half[:, None] * P1) * t_rem[None, :]
    A2 = (t_half[:, None] * P2) * t_rem[None, :]
    def mat_abs(A):
        _, s, vh = np.linalg.svd(A, full_matrices=True)
        return (vh.conj().T * s) @ vh
    H = mat_abs(A1) + mat_abs(A2)
    eH = np.maximum(np.linalg.eigvalsh(0.5 * (H + H.conj().T)), 0.0)
    normHp = float(np.sum(eH ** p) ** (1.0 / p))
    return 1.0 / normHp


def test_hardy_continuous(p=1.5):
    print(f"\n=== Open Question 1: Continuous-Spectrum Hardy Projection Test (p={p}) ===")
    C2_32 = ((107.0 + 51.0 * np.sqrt(17.0)) / 256.0) ** (1.0 / 6.0)
    print(f"Benchmark C_{{3/2,2}}(2) = {C2_32:.12f}")
    for N in [32, 64, 128]:
        theta = np.linspace(0, 2 * np.pi, N, endpoint=False)
        # 1. Smooth log-density: a * cos(theta)
        best_smooth = 0.0
        for a in [0.5, 1.0, 1.5, 2.0, 3.0, 5.0]:
            r = hardy_ratio(a * np.cos(theta), p, N)
            best_smooth = max(best_smooth, r)
        # 2. Discontinuous step function: 1 on [0, 2pi*frac], c on rest
        best_step = 0.0
        best_step_cfg = None
        for frac in [0.1, 0.25, 0.5]:
            for log_c in [-1.0, -2.0, -3.0, -5.0, -8.0]:
                lf = np.where(theta < 2 * np.pi * frac, 0.0, log_c)
                r = hardy_ratio(lf, p, N)
                if r > best_step:
                    best_step = r
                    best_step_cfg = (frac, log_c)
        # 3. Two-scale spiky density (delta-like vs flat)
        best_spike = 0.0
        for log_c in [-2.0, -4.0, -6.0]:
            lf = np.full(N, log_c)
            lf[0] = 0.0
            r = hardy_ratio(lf, p, N)
            best_spike = max(best_spike, r)
        print(f"N={N:3d}: smooth_cos={best_smooth:.10f}, step{best_step_cfg}={best_step:.10f}, spike={best_spike:.10f}")
    # Also free Nelder-Mead / Powell optimization over Fourier modes of log f(theta) at N=64
    N = 64
    theta = np.linspace(0, 2 * np.pi, N, endpoint=False)
    def neg_hardy_fourier(coeffs):
        lf = np.zeros(N)
        for k, c in enumerate(coeffs, start=1):
            lf += c * np.cos(k * theta)
        return -hardy_ratio(lf, p, N)
    res = opt.minimize(neg_hardy_fourier, np.array([2.5, 0.5, 0.2, 0.1, 0.05, 0.02]), method='Powell')
    print(f"N=64 optimized 6-harmonic even f(theta): ratio = {-res.fun:.12f} (still below C2 = {C2_32:.12f}? {-res.fun < C2_32})")
    return {"C2": C2_32, "hardy_opt_N64": float(-res.fun)}


# =============================================================================
# Part 3: Open Question 2 — p -> 1+ quadratic scaling (C_{p,2}(n) - 1) / (p - 1)^2
#   and inf Tr(T^alpha H) / Tr(T) over POVMs!
# =============================================================================

def exact_c2_limit():
    # u * tanh(u) = 1
    u = opt.brentq(lambda x: x * np.tanh(x) - 1.0, 0.5, 2.0)
    return 0.5 * (u / np.cosh(u)) ** 2, u


def exact_C_p2_dim2(p):
    def neg_R(log_t):
        t = np.exp(log_t)
        a = p / (2.0 - p)
        return -(np.sqrt(t + 1.0) * ((t ** a + 1.0) ** ((2.0 - p) / (2.0 * p))) / ((t ** p + 1.0) ** (1.0 / p)))
    res = opt.minimize_scalar(neg_R, bounds=(0.0, 12.0), method='bounded', options={'xatol': 1e-13})
    return -res.fun, np.exp(res.x)


def test_p_to_1_scaling():
    c2_lim, u_star = exact_c2_limit()
    print(f"\n=== Open Question 2: p -> 1+ Scaling Analysis ===")
    print(f"Exact n=2 analytical limit: lim_{{p->1+}} (C_{{p,2}}(2) - 1)/(p-1)^2 = {c2_lim:.12f} (u* = {u_star:.10f}, t* -> e^{{2u*}} = {np.exp(2*u_star):.6f})")

    eps_list = [0.25, 0.1, 0.05, 0.02, 0.01]
    scaling_data = []
    for eps in eps_list:
        p = 1.0 + eps
        c2, t2 = exact_C_p2_dim2(p)
        row = {"eps": eps, "p": p, "C2": c2, "q2": (c2 - 1.0) / (eps ** 2), "t2": t2}
        # Optimize n = 4 and n = 6 with Theorem 5 PSD formulation!
        rng = np.random.default_rng(777)
        for n in [4, 6]:
            ranks = [n // 2, n // 2]
            best_C = c2
            for trial in range(10):
                x0 = rng.standard_normal(sum(n * r for r in ranks)) * 0.5
                res = opt.minimize(psd_obj_and_grad, x0, args=(p, 2, n, ranks),
                                   jac=True, method='BFGS', options={'gtol': 1e-13, 'maxiter': 3000})
                if -res.fun > best_C:
                    best_C = -res.fun
            row[f"C{n}"] = best_C
            row[f"q{n}"] = (best_C - 1.0) / (eps ** 2)
            row[f"gap{n}_over_eps2"] = (best_C - c2) / (eps ** 2)
        scaling_data.append(row)
        print(
            f"eps={eps:.3f}: (C2-1)/eps^2={row['q2']:.8f} (t2={t2:.3f}) | "
            f"(C4-1)/eps^2={row['q4']:.8f} (+{row['gap4_over_eps2']:.3e}) | "
            f"(C6-1)/eps^2={row['q6']:.8f} (+{row['gap6_over_eps2']:.3e})"
        )
    return {"c2_limit": c2_lim, "u_star": u_star, "rows": scaling_data}


def test_dual_trace_infimum():
    """Minimize Tr(T^alpha H) / Tr(T) directly over W_k = Z_k Z_k^T (m=2, n=2, 4, 6) at p=3/2 and p=1.05."""
    print("\n=== Open Question 2b: Dual Trace Functional inf Tr(T^alpha H) / Tr(T) ===")
    for p in [1.5, 1.1, 1.05]:
        alpha = 1.0 - 1.0 / p
        eps = p - 1.0
        rng = np.random.default_rng(123)
        for n in [2, 4]:
            ranks = [n // 2, n // 2]
            def dual_obj(params):
                idx = 0
                Ws = []
                for rk in ranks:
                    Z = params[idx:idx+n*rk].reshape(n, rk)
                    idx += n * rk
                    Ws.append(Z @ Z.T)
                T = sum(Ws)
                trT = np.trace(T)
                if trT <= 1e-30:
                    return 1.0
                eT, vT = np.linalg.eigh(0.5 * (T + T.T))
                eT = np.maximum(eT, 1e-14 * trT)
                T_ma = (vT * (eT ** (-alpha))) @ vT.T
                T_a = (vT * (eT ** alpha)) @ vT.T
                H = np.zeros((n, n))
                for W in Ws:
                    _, s, vt = np.linalg.svd(W @ T_ma, full_matrices=True)
                    H += (vt.T * s) @ vt
                return float(np.trace(T_a @ H) / trT)
            best_val = 1.0
            for _ in range(12):
                x0 = rng.standard_normal(sum(n * r for r in ranks)) * 0.5
                res = opt.minimize(dual_obj, x0, method='Powell', options={'ftol': 1e-12, 'xtol': 1e-10})
                if res.fun < best_val:
                    best_val = res.fun
            print(f"p={p:.2f} (alpha={alpha:.4f}), n={n}: min Tr(T^a H)/Tr(T) = {best_val:.10f}  => upper bound 1/val = {1/best_val:.10f}  ((1/val - 1)/eps^2 = {(1/best_val - 1)/eps**2:.5f})")


if __name__ == "__main__":
    t0 = time.time()
    verify_psd_gradient()
    res_p32 = run_psd_staircase(1.5, "3/2", [2, 4, 6, 8, 10, 12, 14], seed=101)
    res_p43 = run_psd_staircase(4.0 / 3.0, "4/3", [2, 4, 6, 8, 10, 12], seed=202)
    res_hardy = test_hardy_continuous(1.5)
    res_scaling = test_p_to_1_scaling()
    test_dual_trace_infimum()
    out = {
        "psd_staircase_p32": res_p32,
        "psd_staircase_p43": res_p43,
        "hardy_test": res_hardy,
        "p_to_1_scaling": res_scaling,
    }
    with open("/home/marcio/Projects/mi20-subquadratic-lee/open_core_investigation.json", "w") as f:
        json.dump(out, f, indent=2)
    print(f"\nDone in {time.time() - t0:.1f}s! Saved open_core_investigation.json")
