# MexB Natural Product Docking

Computational investigation of natural-product-derived compounds targeting the MexB efflux pump of *Pseudomonas aeruginosa*.

## Project Overview

This project investigates natural-product-derived compounds as potential ligands of the MexB efflux pump, a component of the MexAB-OprM multidrug efflux system in *Pseudomonas aeruginosa*.

The computational workflow includes:

1. Protein structure preparation
2. Chain B selection from PDB structure 21FO
3. Native-ligand redocking validation using CA7
4. Virtual screening of a natural-product compound library
5. GNINA-based molecular docking
6. Multi-metric candidate ranking
7. Binding-pocket and residue analysis
8. Natural-product provenance and structure verification
9. ADMET and toxicity prediction
10. hERG liability assessment using multiple computational models
11. Lead optimization of selected candidates
12. Analog design and docking evaluation

## Target

- Protein: MexB efflux pump
- Organism: *Pseudomonas aeruginosa*
- PDB structure: 21FO
- Working chain: B
- Gene: mexB / PA0426

## Docking Validation

The native ligand CA7 was redocked into the prepared MexB Chain B structure before screening.

The redocking validation was used as a quality-control step for the docking protocol.

## Virtual Screening

A filtered natural-product library was screened using GNINA.

The final screening set contained 4,980 valid compounds with 3D conformations.

The screening protocol used:

- GNINA
- Exhaustiveness: 8
- Number of modes: 3
- CNN rescoring
- MexB Chain B docking box centered around the validated binding region

## Candidate Selection

Candidate prioritization considered multiple computational criteria, including:

- Docking affinity
- GNINA CNNscore
- CNNaffinity
- CNN-VS
- Binding-pocket occupancy
- Core-residue proximity
- Structural diversity
- Natural-product provenance
- Structure identity verification
- ADMET and toxicity predictions

## Lead Optimization

CNP0310590.1 was investigated further as a lead candidate.

The optimization workflow included:

- hERG liability assessment
- ADMET profiling
- Rational analog design
- O-demethylation and N-demethylation strategies
- Analog docking
- Comparison of binding-pocket residue coverage

## Important Scientific Note

All computational predictions in this repository are hypothesis-generating.

Docking scores, machine-learning predictions, ADMET predictions, and toxicity models do not constitute experimental evidence of biological activity or safety.

Experimental validation is required to confirm MexB inhibition and the safety profile of prioritized compounds.

## Reproducibility

Software versions, computational environments, scripts, input structures, and selected results are documented throughout the repository.

## Project Status

This repository presents a curated computational investigation
of natural-product candidates targeting the MexB efflux pump
of *Pseudomonas aeruginosa*.

The current work includes structure preparation, molecular
docking, redocking validation, candidate prioritization,
provenance assessment, and computational ADMET/toxicity
evaluation.

All findings are computational predictions and require
experimental validation before any conclusions can be drawn
about MexB inhibition, antibacterial activity, or safety.

The repository is maintained as an ongoing research project.
