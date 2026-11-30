# Independent audit of volcase’s 27-disk result

**Audit submitted by Wesley ter Haar ([@mmwth](https://github.com/mmwth))** · November 29, 2026

Research direction and submission by Wesley ter Haar. OpenAI Codex assisted with reproducing the computation, implementing the additional geometric checker, verifying the evidence and drafting this audit. The original 27-disk argument and proof archive are due to [volcase](https://github.com/volcase/open-math-agents/tree/e5db27b8446883ec35287a63d8c06d5d409a195b/research/triangle27).

The fixed-size claim is that 27 and 28 disks require the same least equilateral triangle. In units of one center spacing, its center triangle has side 6. For disks of radius one, the outer side is 12 + 2√3. The claimant is volcase. This packet provides a replication and a separate check of the continuous geometric step.

## Published run

We downloaded the proof archive pinned to commit e5db27b8446883ec35287a63d8c06d5d409a195b. Its SHA-256 matched the published 9ff33378b004060860f4c0ccb1eea34730a07616eaa9408117578e2b48f4171f. We verified each file listed in its checksum manifest and started a new sweep with an empty checkpoint. [Published proof and archive](https://github.com/volcase/open-math-agents/tree/e5db27b8446883ec35287a63d8c06d5d409a195b/research/triangle27)

All 386 batches reproduced the archived per-batch counts, including 8,243,749 geometric search nodes. The sweep accounts for 38,567,100 choices of 24 occupied noncorner tiles among 33, with 33,208,426 ranks discarded by coarse geometry and 4,536,691 by symmetry in the production counting order. The remaining 821,983 cases all closed.

We reran the packet's independent coarse census. It counts 4,926,458 labeled survivors before symmetry and the same 821,983 classes afterward. It computes region capacities independently, regenerates adjacency cycles, and uses fixed-set counts. The 280 distinct forbidden-pattern classes were also rechecked. The quarter-tile solver excluded 278 directly and the other two contained already excluded patterns. The positive 26-point control survived. The 22 structured and 128 random continuous cases supplied by the project reproduced their archived results. A pure-JavaScript replay of ranks 4,800,000 to 4,899,999 independently reproduced 9,683 full checks and 75,854 nodes for that shard.

## A different continuous checker on every surviving case

We instrumented the pinned coarse census only at its output stage. It emits the least occupied 33-bit mask from each symmetry orbit. The selector verifies its output size against the independently computed average number of fixed points. An input check found 821,983 distinct masks, each with 24 bits set. The C++ program independently rebuilds and orders the tiles, then uses the interval method in Proof20.md. It uses freely varying real position regions bounded with integers. No production distance-clipping routines, forest weights, archived fine trees, learned-pattern predicates or WebAssembly enter this second geometric search. The list of starting masks still uses the audited coarse exclusions from the original packet.

The same local argument as for 20 points gives an isolation threshold of 1/22 in maximum axial coordinate displacement. The certificate for side 6 covers all six noncorner vacancy classes, with 864 signed functionals. At integer scale 120,000, residual coefficient errors have absolute sum at most 10. For a signed functional attaining −E, residual error e changes the bound to (120,000−‖e‖₁) E ≤ B h. The exact verifier finds B/(120,000−‖e‖₁) ≤ 11/2 throughout.

| Independent interval run | Result |
| --- | ---: |
| Initial patterns | 821,983 |
| Patterns exhausted | 821,983 |
| Patterns unresolved | 0 |
| Search nodes | 20,512,591 |
| Leaves closed by interval inconsistency | 6,503,307 |
| Leaves closed by the local lemma | 4,163,980 |
| Maximum branch depth | 41 |

Every starting mask has exactly one receipt. Each closed binary tree satisfies nodes = 2 × leaves − 1. The separate solver required no higher-precision retry for these 821,983 patterns. The 662-case sample in the packet includes 512 cases beyond the author's two published samples.

## Scope

Together, these checks reproduce the published coverage and independently exhaust its surviving continuous configurations with a different solver. The geometric proof uses the 60-degree corner reduction, bounded occupancy of unit tiles, Oler's inequality for the coarse windows, symmetry of the triangle, the checked forbidden patterns, and the certified local lemma. The case statement in the original Lean development takes a geometric obstruction as an explicit hypothesis. Our work checks that obstruction computationally. We did not derive it inside the Lean kernel or rerun the upstream Lean build, and we claim no external peer review.

[Left to Solve problem](https://lefttosolve.com/p/wp-erdos-oler-conjecture) · [Folkman and Graham on Oler’s inequality](https://doi.org/10.4153/CMB-1969-096-7)
