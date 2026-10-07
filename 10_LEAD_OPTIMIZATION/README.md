# Lead Optimization

## Objective

A small rational analog-design workflow was performed for the prioritized lead candidate CNP0310590.1.

The objective was to explore whether selected structural modifications could alter predicted ADMET or hERG-related liabilities while retaining favorable predicted interaction with the MexB binding region.

## Parent Lead

The parent compound was:

- Compound ID: CNP0310590.1
- Natural-product origin: *Erythroxylum rotundifolium*
- Chemical class: tropane alkaloid

The parent compound is a previously characterized natural product. The project does not claim that it is a novel chemical entity.

## Analog Design

Nine structures were considered in the rational analog library:

1. ORIGINAL
2. O_DEMETHYL_1
3. O_DEMETHYL_3
4. N_DEMETHYL
5. DI_O_DEMETHYL_1_2
6. DI_O_DEMETHYL_1_3
7. N_DEMETHYL_O_DEMETHYL_1
8. N_DEMETHYL_O_DEMETHYL_3
9. TRI_O_DEMETHYL

The modifications were designed primarily around O-demethylation and N-demethylation strategies.

## ADMET and hERG Analysis

The analogs were compared using computational ADMET and toxicity predictions.

The analysis considered endpoints including:

- hERG liability
- AMES-related prediction
- ClinTox-related prediction
- DILI-related prediction
- carcinogenicity-related prediction
- skin sensitization
- physicochemical properties
- structural alert filters

The purpose was comparative prioritization rather than experimental safety assessment.

## Analog Docking

Selected analogs were docked against MexB Chain B using GNINA.

The docking analysis considered:

- minimized affinity
- CNNscore
- CNNaffinity
- CNN-VS
- proximity to the predefined MexB core-residue set

The residue analysis is proximity-based and should not be interpreted as definitive experimental interaction assignment.

## Interpretation

Some analogs showed reduced predicted hERG liability relative to the parent compound, but improvements in one computational endpoint were not necessarily accompanied by improved docking or overall ADMET profiles.

Therefore, analog prioritization was based on the combined computational evidence rather than hERG prediction alone.

## Technical Note

The analog structures were generated from SMILES and subsequently used for GNINA docking.

GNINA reported that some input molecules were tagged as 2D despite having nonzero Z coordinates.

The resulting analog docking data are therefore considered exploratory.

For publication-grade robustness, the selected analogs should be regenerated with explicitly validated 3D conformers and redocked under the finalized protocol.

## Scientific Note

The analog-design workflow is hypothesis-generating.

Computational docking, ADMET predictions, and hERG predictions do not establish experimental efficacy, safety, or electrophysiological behavior.
