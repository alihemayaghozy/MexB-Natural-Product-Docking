# Candidate Selection

## Objective

Candidate selection was performed after the GNINA virtual screening campaign to prioritize compounds for detailed structural, provenance, and downstream computational analysis.

## Selection Strategy

Candidates were evaluated using multiple complementary criteria rather than relying on a single docking score.

The selection workflow considered:

- GNINA minimized affinity
- CNNscore
- CNNaffinity
- CNN-VS
- docking rank
- binding-pocket occupancy
- proximity to key MexB Chain B residues
- core-residue coverage
- structural diversity
- natural-product provenance
- structure identity verification

## Binding-Site Analysis

Prioritized compounds were evaluated for their interaction with the MexB Chain B binding region.

A set of recurrent pocket residues was used as a structural reference during candidate prioritization.

The core residue set included:

- PHE136
- LYS134
- VAL139
- PHE178
- TYR327
- PHE573
- PHE610
- VAL612
- PHE615
- PHE628
- MET630
- LEU672

Residue-level analysis was used as supporting structural evidence and was not treated as an independent experimental measurement of binding affinity.

## Consensus Ranking

A consensus-ranking workflow was used to reduce dependence on any single docking metric.

High-ranking compounds were subsequently subjected to additional structural and provenance verification.

## Final Candidate Sets

The project contains both:

1. an original/reference candidate set retained for comparison, and
2. subsequently prioritized candidate sets generated from the larger screening campaign.

The original/reference set is preserved unchanged for reproducibility.

## Scientific Interpretation

Candidate prioritization identifies compounds with favorable computational profiles for further investigation.

Docking and computational scoring do not establish experimental MexB inhibition.

Experimental validation is required to determine biological activity.
