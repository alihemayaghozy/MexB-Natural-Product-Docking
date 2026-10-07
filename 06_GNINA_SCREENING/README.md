# GNINA Virtual Screening

## Objective

A virtual screening campaign was performed to identify natural-product-derived compounds with favorable predicted binding to the MexB efflux pump.

## Target

- Protein: MexB
- PDB structure: 21FO
- Working chain: B
- Docking receptor: prepared MexB Chain B structure

## Docking Software

GNINA version 1.3.2 was used for molecular docking and CNN-based rescoring.

## Docking Box

The screening box was centered at:

- X = 71.133 Å
- Y = 14.079 Å
- Z = 10.121 Å

Box dimensions:

- X = 21 Å
- Y = 28 Å
- Z = 18 Å

## Screening Parameters

- Exhaustiveness: 8
- Number of poses per compound: 3
- CNN scoring: rescore

## Screening Set

A total of 4,980 chemically valid compounds with 3D conformations were screened.

The screening was executed in batches to improve computational manageability.

## Primary Recorded Metrics

For each compound, the workflow retained:

- minimizedAffinity
- CNNscore
- CNNaffinity
- CNN-VS
- docking rank
- compound identifier
- source/provenance information

## Post-Docking Analysis

Docking results were subsequently subjected to multi-metric ranking, binding-pocket analysis, residue-level analysis, structural diversity assessment, and natural-product provenance verification.

## Data Handling

The raw GNINA batch files and large screening input structures are retained locally and are not included in this Git repository.

Processed screening results and selected analysis tables are included for reproducibility and documentation.
