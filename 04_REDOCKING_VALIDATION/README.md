# CA7 Redocking Validation

## Purpose

Native-ligand redocking was performed as a quality-control step before the virtual screening campaign.

The experimentally observed CA7 binding pose in the MexB structure was used as the reference.

## Target Structure

- PDB: 21FO
- Protein: MexB
- Organism: *Pseudomonas aeruginosa*
- Working chain: B
- Native ligand: CA7

## Docking Protocol

The redocking was performed using GNINA.

The docking search region was centered around the experimentally observed CA7 binding site.

## Validation Metrics

A total of 20 valid redocked pose records were evaluated against the experimental CA7 reference.

All 20 poses showed a full chirality-aware chemical match with the reference ligand.

Two poses achieved a raw heavy-atom RMSD of 2.0 Å or less.

- Best raw RMSD: 1.1786 Å
- Best aligned RMSD: 0.9739 Å
- Poses with raw RMSD <= 2.0 Å: 2/20
- Chemical matching failures: 0
- Processing errors: 0

Raw RMSD was calculated without superimposing the ligand coordinates and therefore evaluates pose reproduction in the receptor coordinate frame.

Aligned RMSD was calculated after optimal rigid-body alignment and describes ligand conformational similarity independently of its original placement in the receptor.

## Conclusion

The redocking assessment confirmed chemical identity and stereochemical consistency across all 20 evaluated poses.

However, only two poses achieved a raw heavy-atom RMSD of 2.0 Å or less. The best raw RMSD was 1.1786 Å, while the best aligned RMSD was 0.9739 Å.

These results provide evidence of pose reproducibility for selected GNINA solutions, but should not be interpreted as uniformly successful pose recovery across all generated poses.

## Scientific Note

The 2.0 Å RMSD threshold is a commonly used practical benchmark, not a universal criterion.

Redocking validation supports the geometric reproducibility of the docking protocol but does not establish biological activity for newly screened compounds. Experimental validation remains necessary.
