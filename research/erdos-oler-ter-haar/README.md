# Twenty disks in an equilateral triangle

**Wesley ter Haar ([@mmwth](https://github.com/mmwth))** · Research direction and submission · November 29, 2026

This note gives a computer-assisted proof candidate for the 20-disk instance of the Erdős–Oler conjecture and a reproducibility audit of volcase’s 27-disk result. OpenAI Codex assisted with the mathematical analysis, implementation, computations, verification and writing. [Left to Solve problem](https://lefttosolve.com/p/wp-erdos-oler-conjecture)

## Results for review

- **20 disks.** Twenty and twenty-one disks of radius one appear to need the same smallest equilateral triangle, of side 10 + 2√3. Our computation exhausted all 26,334 labeled occupancy patterns. A second implementation using the same verified local bound closed all 4,479 symmetry classes. Charles Payan stated in 1997 that his method extends to this case. [Mathematical argument](Proof20.md) · [Payan’s paper](https://doi.org/10.1016/S0012-365X(96)00201-4)
- **27 disks.** We reproduced all 386 batches of volcase’s published calculation. A separate continuous-geometry checker closed every one of the 821,983 surviving patterns from its coarse filters. Volcase is credited for the original proof. [Audit](Audit27.md) · [Original proof archive](https://github.com/volcase/open-math-agents/tree/e5db27b8446883ec35287a63d8c06d5d409a195b/research/triangle27)

The geometric computations run outside Lean. External mathematical review is pending. The general conjecture remains open.

## Read and replay

[Illustrated research note (PDF)](Research-note.pdf) · [Complete evidence and source code (ZIP)](Erdos_Oler_Wesley_ter_Haar_Review.zip) · [Citation](CITATION.cff)

The archive includes the run receipts, exact local certificates, source, checksums and replay instructions. Extract it and run `python3 verify20.py` in the extracted directory with a C++17 compiler available. For the 27-disk audit, open the enclosed README for the pinned upstream dependency and replay commands.

Archive SHA-256: `847d8ad69026f2bce64a67956ac8944480afb242081011c8143c247c3acdfc34`.
