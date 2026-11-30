# Twenty disks in an equilateral triangle

**Wesley ter Haar ([@mmwth](https://github.com/mmwth))** · November 29, 2026

Research direction and submission by Wesley ter Haar. OpenAI Codex assisted with the mathematical analysis, implementation, computations, checks and drafting. This computational proof candidate is submitted for external review.

## Statement

Twenty identical disks have the same least enclosing equilateral triangle as twenty-one. For disks of radius one the asserted outer side is **10 + 2√3**. The computation below concerns the single case with six rows of disks. The general Erdős–Oler conjecture concerns every triangular number.

Normalize the required center separation to one diameter. The target is the assertion that 20 centers require a center triangle of side at least 5. A six-row triangular lattice of side 5 contains 21 sites at pairwise distance at least one. Removing any site gives an upper bound of 5 for 20 centers. Since adding a center cannot decrease the required side, the lower bound for 20 will also give equality for 21. Returning to disks of radius one doubles the center-triangle side. Offsetting its three sides outwards by one adds 2√3 to the side of the container.

## From arbitrary real placements to 26,334 starting cases

1. If a smaller center triangle existed, scale it to side 5. All pairwise spacings would become strictly greater than one. It suffices to rule out that strict system on the closed side-5 triangle.
2. Move a nearest point to the first corner. For another center, let its corner distance be R and let the moved point's original corner distance be r ≤ R. The two corner rays make an angle of at most 60 degrees. The old squared distance is at most R² + r² − Rr ≤ R². Therefore this motion preserves strict separation. Repeat for the other corners. A previously occupied corner is distance 5 from the next corner. Points other than the other two vertices are strictly closer than 5, so one can preserve every earlier anchor. This operation imposes no symmetry on the other centers.
3. The triangle has 25 closed equilateral unit tiles. A unit tile has diameter one and can contain at most one strictly separated center. Each anchored corner fixes its corner tile. Assign the 17 remaining points to 17 distinct tiles out of 22. A point on an edge may be assigned to any containing tile. Checking every 5-tile vacancy set among these 22 covers such choices, including boundary placements.
4. The primary run visited all 26,334 labeled choices. The second implementation checked all 4,479 classes under the six triangle symmetries. The latter comprise 4,299 classes of size six and 180 classes of size three. Symmetry identifies equal searches and imposes no symmetry condition on the points.

## Continuous intervals and exact distance pruning

Use axial coordinates (x,y) with Euclidean embedding (x + y/2, √3 y/2). A point in the triangle has three nonnegative coordinates (x,y,5−x−y). If a,b,c are the differences of those coordinates between two points, their sum is zero, and squared distance is (a² + b² + c²)/2. All interval endpoints used by the primary checker are stored as integer numerators over 576. The points range over the entire real intervals.

Each unit tile starts with closed lower and upper bounds on its three coordinates. The checker intersects these bounds with the fixed coordinate sum. From a pair of point boxes it forms an outer bound on their three differences. The zero-sum section of this box is a convex polygon, possibly degenerate. Its maximum squared norm occurs at a vertex. Every such vertex can be found by choosing endpoints for two of the three coordinates and computing the third. This applies to segments and singletons as well. If the entire polygon has squared distance at most one, no strict packing occurs in this branch.

The same test can eliminate a lower or upper slice in one difference coordinate. The checker uses monotone bisection on *integer endpoints* to tighten the two point boxes. It keeps the boundary when it discards a slice. Each contraction therefore preserves every strictly feasible placement. The subsequent binary subdivisions use closed halves sharing the midpoint. They cover their whole parent. An exhausted node budget or unresolved positive-width region is recorded as open. Neither occurred in the completed run.

## Exact local exclusion

Let E be the largest of |u|, |v| and |u+v| over displacements of individual points matched to lattice sites. If every point lies within E < 1/18 of a site in this norm, the sites assigned to a strictly feasible placement must be distinct. The Euclidean norm of any displacement is at most its axial maximum, so two points matched to the same site would be at distance less than 2/18. The anchored corners match themselves. Thus exactly one of the 21 sites is missing, and it is a noncorner site. There are four such vacancy types up to the six triangle symmetries.

For an original unit contact in direction (a,b), write (u,v) for the relative displacement of its ends. The new squared length equals

    1 + L + Q, where L = (2a+b)u + (a+2b)v, and Q = u² + uv + v².

Let h be the maximum of 0 and −L over those contacts. Boundary points must have nonnegative inward displacement components, and the three corner displacements are zero. The included nonnegative integer multipliers combine these wall and edge inequalities to give E ≤ (9/2)h. The Python verifier rebuilds the edge and wall matrices directly from the sites. It checks all 408 signed coordinate inequalities across the four vacancy types. At scale 120,000 every coefficient identity has zero residual.

To see the implication of a multiplier, choose the signed coordinate functional t attaining t(u) = −E. If the nonnegative weighted rows have action S t and total contact weight B, then −S E ≥ −B h. The wall terms are nonnegative. The largest B/S is 9/2. A rotation or reflection of the triangle permutes the three axial forms up to sign, so this bound covers all 18 allowable labeled vacancies.

If E > 0, then h > 0. On an edge attaining h, strict separation gives h < Q ≤ 4E². Combining with E ≤ (9/2)h gives E > 1/18. This contradicts the strict local-box threshold. At E = 0 surviving neighboring lattice sites have distance exactly one. This closes the equality limit of the interval search.

## Reproduction and checks

The primary C++17 verifier used 378,824 search nodes for the 26,334 labeled cases. It closed 155,431 leaves by interval contradictions and 47,148 by the local lemma. The maximum depth was 26. A second build with undefined-behavior checks produced identical case-by-case output. In 567 positive controls the geometric contractor retained explicit, strictly separated 20-point placements in slightly larger triangles. Those controls include all 21 choices of a vacant lattice site at three near-threshold spacings. The 3,990 construction checks cover every pair for all 21 choices of the deleted point.

A second search adapted volcase's ternary-subdivision and coordinate-difference checker. It closed all 4,479 classes using 78,818 final-run nodes. Four cases met the first pass's node cap at denominator 96. Rerunning those four at denominator 192 closed each one. The implementations share the local lemma and its integer certificate. They use different global searches, cell enumeration orders, and branching rules. The primary verification is self-contained and needs Python 3 and a C++17 compiler.

    python3 verify20.py

The evidence is a replayable computer-assisted argument. Independent mathematical review and an end-to-end proof in Lean are pending. The paper gives no priority claim.

## Prior work

Charles Payan proved the 14-disk case and wrote in 1997 that his method extends to 20. Our contribution here is a separately reproducible computational argument for the 20-disk case. The original conjecture and the triangular arrangement precede this work. [Payan, Discrete Mathematics (1997)](https://doi.org/10.1016/S0012-365X(96)00201-4)

Davis gives local rigidity results for single-site deletions. The checker in this packet requires a quantitative neighborhood and verifies its 20-point constant by exact, finite inequalities. [Davis's research notes](https://itsdavis.com/solved-conjectures/docs/erdos-oler-research/)

The 27-disk proof packet by volcase motivated the method. Its multiplier routine suggested weights that our code checks independently. Its archived secondary solver was adapted for a second 20-disk implementation. [Pinned 27-disk packet](https://github.com/volcase/open-math-agents/tree/e5db27b8446883ec35287a63d8c06d5d409a195b/research/triangle27) · [Left to Solve problem](https://lefttosolve.com/p/wp-erdos-oler-conjecture)
