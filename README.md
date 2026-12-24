# Counterexamples to Schreyer, Paulin and Trutschnig's upper bound for extreme-value copulas

**Authors:** Haobo Ma, Wenlin Zhang

We refute the upper bound in Schreyer, Paulin and Trutschnig's conjecture (C2) (arXiv:1502.04620v2, Section 6, p. 18, 2017) by constructing symmetric extreme-value copulas, complementing Mroz and Trutschnig's sharp lower bound (2018, Theorem 3.3). At Kendall's τ = t, the supremum of Spearman's ρ exceeds 3t/2 by 3t²/16 − 3t²/(4 log(1/t)) + o(t²/log(1/t)) as t decreases to zero. The same expansion holds for symmetric analytic Pickands functions. An explicit family gives ρ > 3t/2 throughout 0 < t ≤ 334/9065.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.25600983](https://doi.org/10.5281/zenodo.25600983)
- Concept DOI: [https://doi.org/10.5281/zenodo.25600982](https://doi.org/10.5281/zenodo.25600982)
- License: CC-BY-4.0
- Version: 1
- Mathesis record: [schreyer-paulin-trutschnig-c2](https://mathesis-omega-research.apps.chrono-ai.fun/papers/schreyer-paulin-trutschnig-c2?version=1)

## How to cite

Haobo Ma, Wenlin Zhang (2026). Counterexamples to Schreyer, Paulin and Trutschnig's upper bound for extreme-value copulas. Mathesis, version 1. https://doi.org/10.5281/zenodo.25600983

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/806bbaa02ba8a926d25aee810c677646f47e5e3d/D5/S3/Analytic/Probability/ExtremeValueCopula/SchreyerPaulinTrutschnigC2.lean) | No public receipt |
| Theorem (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/806bbaa02ba8a926d25aee810c677646f47e5e3d/D5/S3/Analytic/Probability/ExtremeValueCopula/SchreyerPaulinTrutschnigC2.lean) | No public receipt |
| Corollary (s3) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/806bbaa02ba8a926d25aee810c677646f47e5e3d/D5/S3/Analytic/Probability/ExtremeValueCopula/SchreyerPaulinTrutschnigC2.lean) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
