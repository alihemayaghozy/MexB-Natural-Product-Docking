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

## Validation Metric

The primary validation metric was heavy-atom RMSD between the experimentally observed CA7 structure and the computationally redocked pose.

The best redocked pose reproduced the experimental ligand orientation with an RMSD below 1 Å.

A representative GNINA pose showed an RMSD of approximately 1.23 Å, while the best-matching pose showed an RMSD of approximately 0.97 Å.

## Conclusion

The CA7 redocking reproduced the experimentally observed binding orientation with sub-angstrom RMSD for the best-matching pose.

Therefore, the docking setup was considered suitable for proceeding to the virtual screening stage.

## Scientific Note

Redocking validation supports the geometric reproducibility of the docking protocol but does not by itself establish biological activity for newly screened compounds.
