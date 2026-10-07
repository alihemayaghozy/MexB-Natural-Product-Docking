# Novelty and Natural-Product Provenance

## Objective

Prioritized compounds were subjected to additional structure and provenance verification after virtual screening.

The purpose of this stage was to confirm compound identity, document natural-product provenance, and assess whether the proposed target application had been previously investigated.

## Provenance Verification

COCONUT metadata and additional structure-level information were used to document:

- compound identifiers
- canonical structures
- molecular formulas
- molecular weights
- organism information
- collection information
- reported literature references
- DOI information when available
- chemical classification

## Structure Verification

Prioritized compounds were checked using structure identifiers and standardized chemical representations.

Where available, canonical SMILES, InChI, InChIKey, molecular formula, and molecular-weight information were retained to support exact structure matching.

## Novelty Assessment

Novelty was evaluated at the level of the proposed MexB-targeting application rather than assuming that the chemical compounds themselves were previously unknown.

A compound may be a previously characterized natural product while still representing an unexplored computational candidate for MexB targeting.

## Literature Context

Literature and provenance checks were used to determine whether prioritized compounds had previously been associated with:

- MexB
- MexAB-OprM
- *Pseudomonas aeruginosa* efflux inhibition
- related multidrug-resistance mechanisms

Absence of an identified prior report is treated as a literature-search finding and not as definitive proof that no previous study exists.

## COCONUT API Quality Control

A COCONUT API quality-control table was generated for seven prioritized compounds.

The QC run returned:

- 2 records with successful API responses
- 5 records that returned HTTP 200 responses but non-JSON content after five attempts

The failed API retrievals are retained explicitly in the QC table and are not interpreted as evidence that the compounds lack natural-product provenance.

Additional provenance sources or manual verification may be required for records with unsuccessful API retrieval.

## Reproducibility

Compound identifiers and structure descriptors are retained so that prioritized compounds can be independently traced back to their source records and supporting literature.

## Scientific Note

Natural-product provenance and novelty assessment provide supporting evidence for candidate prioritization.

They do not establish biological activity, target engagement, or experimental MexB inhibition.
