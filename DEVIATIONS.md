# Statement Fidelity & Scope Audit (`DEVIATIONS.md`)

- **Problem ID**: `mo-375886`
- **Original Source**: [https://mathoverflow.net/questions/375886](https://mathoverflow.net/questions/375886) (MathOverflow open numerical conjecture (0 answers; posed by Mats Granvik in 2020))
- **Frozen Formal Statement**: [`lean/OMAStatements/S_mo_375886.lean`](lean/OMAStatements/S_mo_375886.lean)
- **Statement Author**: `Sudharsan Rajendiran` (third-party frozen statement in `lefttosolve2/open-math-agents`)
- **Target Declaration**: `OMA.S_mo_375886.main`
- **Verified Resolution**: `OMA.solution : type_of% @OMA.S_mo_375886.main` (`proof`)
- **Proof SHA-256**: `6b051700a5ee7de359d9e5517b6a2be3155f536c3e228355905f656b9b3681d7`

## Frozen Main Theorem (`lean/OMAStatements/S_mo_375886.lean`)

```lean
theorem main :
    ∃ L : ℂ, Filter.Tendsto z Filter.atTop (nhds L) ∧ L.re = 1 / 2 := by
  sorry
```

## Scope & Deviations from the Original Problem

- **Scope Audit**: Exact match to MathOverflow #375886 (convergence of z_n to a limit L with Re(L) = 1/2). Largest Lean 4 proof in the archive (5,234 lines).
- **Proof Technique Summary**: Self-contained complex interval arithmetic, certified Euler-Maclaurin remainder bounds, argument-principle isolation of the first zeta zero rho_1, and dominant-singularity asymptotics.

## Verification & Methodology Disclosure

- **AI Assistance Disclosure**: Problem exploration, proof decomposition, Lean 4 formalization, and manuscript drafting were assisted by AI/LLM agents under human curation and verification.
- **Trust Boundary**: Mathematical validity does **not** rely on any LLM claim. The complete proof (`lean/mo-375886.lean`) is verified independently inside the `leanprover/lean4:v4.33.1` kernel against the frozen third-party statement `OMA.S_mo_375886.main` on GitHub-hosted Ubuntu runners (`.github/workflows/lean-verify.yml`), using strictly standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`) with zero `sorry`, `admit`, custom `axiom`, or `native_decide`.
