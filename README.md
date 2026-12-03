# A Formally Verified Proof of Convergence for an Aitken-Type Finite-Difference Limit of the Reciprocal Riemann Zeta Function

[![Lean 4 Kernel CI](https://github.com/h1neolzr7f/riemann-zeta-aitken-limit/actions/workflows/lean-verify.yml/badge.svg)](https://github.com/h1neolzr7f/riemann-zeta-aitken-limit/actions/workflows/lean-verify.yml)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24770165.svg)](https://doi.org/10.5281/zenodo.24770165)
[![License: CC BY 4.0 / MIT](https://img.shields.io/badge/License-CC%20BY%204.0%20%2F%20MIT-blue.svg)](LICENSE)
[![Lean 4](https://img.shields.io/badge/Lean-v4.33.1-blueviolet.svg)](lean/lean-toolchain)

**Authors:** `litangking` ([ORCID 0009-0004-8721-354X](https://orcid.org/0009-0004-8721-354X), corresponding: `dinglitangking@gmail.com`), `yv bian` ([ORCID 0009-0002-6149-1264](https://orcid.org/0009-0002-6149-1264)), `hanhai bei` ([ORCID 0009-0002-3372-995X](https://orcid.org/0009-0002-3372-995X)), `freeman` ([ORCID 0009-0004-0913-7297](https://orcid.org/0009-0004-0913-7297)), `12gg` ([ORCID 0009-0001-2046-7703](https://orcid.org/0009-0001-2046-7703)), `YAN SANG` ([ORCID 0009-0001-8935-8572](https://orcid.org/0009-0001-8935-8572)), and `JKLORI` ([ORCID 0009-0003-8860-3972](https://orcid.org/0009-0003-8860-3972))  
**Affiliation:** Litang Academic Club (理塘学术俱乐部)  
**Preprint PDF:** [`paper/main.pdf`](paper/main.pdf)   · **Statement Audit:** [`DEVIATIONS.md`](DEVIATIONS.md)  
**Problem Reference:** [MathOverflow Question 375886](https://mathoverflow.net/questions/375886) (posed by Mats Granvik, Nov 7, 2020; Lean 4 statement formalized by Sudharsan Rajendiran as `OMA.S_mo_375886.main`)

## Formal Statement (Third-Party Frozen)

From [`lean/OMAStatements/S_mo_375886.lean`](lean/OMAStatements/S_mo_375886.lean) (third-party frozen statement by `Sudharsan Rajendiran`; see [`DEVIATIONS.md`](DEVIATIONS.md)):

```lean
theorem main :
    ∃ L : ℂ, Filter.Tendsto z Filter.atTop (nhds L) ∧ L.re = 1 / 2 := by
  sorry
```

## Main Result

Let $s_0 = \frac{1}{3} + 14i$. For $n \ge 1$, define
$$A_n = \sum_{k=1}^{n} \frac{(-1)^{k-1}\binom{n-1}{k-1}}{\zeta(k/n + s_0)}, \qquad B_n = \sum_{k=1}^{n} \frac{(-1)^{k-1}\binom{n-1}{k-1}}{\zeta(k/n + s_0 + 1/n)}, \qquad z_n = \left(1 - \frac{A_n}{B_n}\right)^{-1} + \frac{1}{n} + s_0.$$
We prove formally in Lean 4 (`OMA.solution`) that $z_n$ converges to the first nontrivial zero $\rho_1 = \frac{1}{2} + i\gamma_1$ ($\gamma_1 \approx 14.13472514$) of $\zeta(s)$, and in particular:
$$\exists\, L \in \mathbb{C}, \quad \lim_{n \to \infty} z_n = L \quad \text{and} \quad \operatorname{Re}(L) = \frac{1}{2}.$$

### Proof Architecture (`lean/mo-375886.lean`)
- **Explicit Order-3 Euler–Maclaurin Formula (`euler_maclaurin_zeta`):** Explicit remainder bound on $\operatorname{Re}(s) > 0, s \neq 1$ via the normalized Bernoulli kernel $|P_3(t)| \le 1/60$.
- **Local Linearization & Banach Contraction (`zeta_linear_approx_on_disk`, `exists_unique_simple_zero_in_ball`):** Certified $N=25$ Taylor bounds on $\overline{B}(\rho_0, 2/5)$ around $\rho_0 = \frac{1}{2} + 14.135i$ yield a $4/5$-contraction $F(z) = z - \zeta(z)/a_0$ on $\overline{B}(\rho_0, 1/5)$; reflection symmetry (`zeta_zero_symm`) locks $\operatorname{Re}(\rho_1) = 1/2$.
- **Fixed-Point Complex Interval Arithmetic & Box Subdivision (`zeta_ne_zero_half_box`, `zeta_unique_simple_zero_on_disk`):** Scale-$10^8$ outward-rounded real/complex intervals, 6 degree-7 Taylor expansions of $E_{16}$, and 8 kernel-decided sub-box checks (`cert_j0`–`cert_j3_TR`) rule out any other zero in $\overline{B}(\frac{5}{6}+14i, \frac{3}{2})$.
- **Cauchy-Integral Pole Extraction (`altSum_inv_node`, `tendsto_z_of_unique_simple_zero`):** Exact alternating binomial identity + contour integral bound on $C(\frac{5}{6}+14i, \frac{3}{2})$ prove exponential dominance at rate $(19/20)^n$, giving $z_n \to \rho_1$.
- **Kernel Hygiene:** 5,234 lines, 291,806 bytes, 141 lemmas/theorems, 113 definitions, 353 `decide` calls; strictly zero `sorry`, `admit`, `axiom`, or `native_decide`.

## Independent Reproduction (< 5 seconds)

```bash
# 1. Run static Lean hygiene audit + 80-digit stdlib Python verification (z_5..z_40 -> rho_1)
python3 scripts/01_verify_independent.py lean/mo-375886.lean reports/verification_report.json


# 3. Recompile paper/main.pdf from LaTeX source (requires tectonic)
python3 scripts/04_build_paper.py paper/main.tex
```

### Lean 4 Kernel Verification

```bash
cd lean
lake exe cache get
lake build OMAStatements.S_mo_375886
lake env lean mo-375886.lean
```

## Scope & Methodology Disclosure

- **Statement Fidelity**: Exact match to MathOverflow #375886 (convergence of z_n to a limit L with Re(L) = 1/2). Largest Lean 4 proof in the archive (5,234 lines).
- **AI Assistance & Trust Boundary**: Open-access Zenodo preprint (not yet peer-reviewed by a traditional journal). Proof exploration, Lean 4 formalization, and manuscript drafting involved AI-assisted workflows under human curation; mathematical correctness rests solely on the Lean 4.33.1 kernel check against the frozen third-party statement (`OMA.S_mo_375886.main`) running publicly in [`.github/workflows/lean-verify.yml`](.github/workflows/lean-verify.yml) and the independent Python replay script. See [`DEVIATIONS.md`](DEVIATIONS.md).

## Repository Layout

| Path | Description |
|---|---|
| `paper/main.pdf`, `paper/main.tex`, `paper/refs.bib` | Publication-grade preprint PDF & LaTeX/BibTeX source |
| `lean/mo-375886.lean`, `lean/OMAStatements/S_mo_375886.lean` | Self-contained Lean 4.33.1 proof & verbatim statement |
| `scripts/01_verify_independent.py` | Standalone 80-digit Python stdlib verifier & Lean hygiene auditor |
| `scripts/02_audit_prior_art.py` | Primary-source MathOverflow / Left-to-Solve / Zenodo / arXiv / OpenAlex auditor |
| `scripts/03_review_harness.py` | Automated Claim-Evidence, Traceability, & Zenodo-readiness harness |
| `scripts/04_build_paper.py` | Tectonic LaTeX build + log QA + PNG page previews |
| `scripts/05_publish_zenodo.py` | Zenodo REST API deposition & DOI publisher |
| `reports/` | Machine-stamped independent verification, prior-art, & review reports |
| `DEVIATIONS.md` | Statement fidelity, scope, and methodology audit |
| `.github/workflows/lean-verify.yml` | Public GitHub Actions Lean 4.33.1 kernel + Python CI |
