import Mathlib

/-!
# Prove that the real part of this limit converges to 1/2

Source: https://mathoverflow.net/questions/375886
Credit: Sudharsan Rajendiran

Let s = 1/3 + 14i. For n ≥ 1 put
  A_n = ∑_{k=1}^n (-1)^{k-1} C(n-1, k-1) / ζ(k/n + s),
  B_n = ∑_{k=1}^n (-1)^{k-1} C(n-1, k-1) / ζ(k/n + s + 1/n),
  z_n = (1 - A_n / B_n)^{-1} + 1/n + s.
The asker conjectures (supported by high-precision numerics in Mathematica and Pari, where z_n
approaches the first nontrivial zeta zero 1/2 + 14.1347...i) that the limit of z_n exists and has
real part 1/2. We state exactly that: z_n converges to some L ∈ ℂ with Re L = 1/2.

Conventions: ζ is Mathlib's riemannZeta; division and inversion in ℂ are the usual field
operations (with x / 0 = 0), which only matters for finitely many n if at all.
-/

namespace OMA.S_mo_375886

/-- The point s = 1/3 + 14i. -/
noncomputable def s0 : ℂ := 1 / 3 + 14 * Complex.I

/-- The alternating binomial sum ∑_{k=1}^n (-1)^{k-1} C(n-1,k-1) / ζ(k/n + t). -/
noncomputable def altSum (n : ℕ) (t : ℂ) : ℂ :=
  ∑ k ∈ Finset.Icc 1 n,
    (-1 : ℂ) ^ (k - 1) * ((n - 1).choose (k - 1) : ℂ) / riemannZeta ((k : ℂ) / n + t)

/-- z_n = (1 - A_n / B_n)^{-1} + 1/n + s with A_n = altSum n s and B_n = altSum n (s + 1/n). -/
noncomputable def z (n : ℕ) : ℂ :=
  (1 - altSum n s0 / altSum n (s0 + 1 / (n : ℂ)))⁻¹ + 1 / (n : ℂ) + s0

theorem main :
    ∃ L : ℂ, Filter.Tendsto z Filter.atTop (nhds L) ∧ L.re = 1 / 2 := by
  sorry

end OMA.S_mo_375886
