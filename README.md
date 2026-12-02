# Lyudogovskiy's local simplex-dimension jump problem

**Authors:** Haobo Ma, Wenlin Zhang

Problem 8.4 of F. B. Lyudogovskiy's Simplex Layers and Phase Boundaries in the Partition Graph (arXiv:2603.29988v1, §8.3, p. 21) asks how much the local simplex dimension can change across one edge. The sharp uniform bound is two: the number of distinct row lengths in the endpoints' common predecessor controls both dimensions. The maximum jump is two at n = 11 and every n ≥ 14. The corner counts also give alternative proofs of S. Patel's solutions to Lyudogovskiy's Problems 6.1 and 6.2 (arXiv:2603.23228v1, §6, p. 12; Conjectures 5.1 and 5.2, p. 9): dimension r first occurs at size 1 + r(r+1)/2, and for r ≥ 2 its first layer consists exactly of the one-cell extensions of the size-r(r+1)/2 staircase.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.24725239](https://doi.org/10.5281/zenodo.24725239)
- Concept DOI: [https://doi.org/10.5281/zenodo.24725238](https://doi.org/10.5281/zenodo.24725238)
- License: CC-BY-4.0
- Version: 3
- Mathesis record: [lyudogovskiy-2026-dimension-jump](https://mathesis-omega-research.apps.chrono-ai.fun/papers/lyudogovskiy-2026-dimension-jump?version=3)

## How to cite

Haobo Ma, Wenlin Zhang (2026). Lyudogovskiy's local simplex-dimension jump problem. Mathesis, version 3. https://doi.org/10.5281/zenodo.24725239

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/e9d90d1f08212410b5c4cc584d3f00cff8c52d20/D5/S3/Combinatorics/Partitions/LyudogovskiyDimensionJump.lean#L752) | No public receipt |
| Lemma (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/e9d90d1f08212410b5c4cc584d3f00cff8c52d20/D5/S3/Combinatorics/Partitions/LyudogovskiyDimensionJump.lean#L752) | No public receipt |
| Corollary (s3) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/e9d90d1f08212410b5c4cc584d3f00cff8c52d20/D5/S3/Combinatorics/Partitions/LyudogovskiyDimensionJump.lean#L752) | No public receipt |
| Corollary (s4) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/e9d90d1f08212410b5c4cc584d3f00cff8c52d20/D5/S3/Combinatorics/Partitions/LyudogovskiyDimensionJump.lean#L752) | No public receipt |
| Proposition (s5) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/e9d90d1f08212410b5c4cc584d3f00cff8c52d20/D5/S3/Combinatorics/Partitions/LyudogovskiyDimensionJump.lean#L752) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
