# ADMET and Toxicity Assessment

## Objective

Computational ADMET and toxicity profiling was performed for prioritized compounds as a secondary filtering and risk-assessment step.

The purpose was to identify potentially unfavorable pharmacokinetic or toxicity characteristics that could influence candidate prioritization and downstream experimental planning.

## Computational Methods

ADMET and toxicity predictions were generated using computational prediction tools and machine-learning models.

The evaluated properties included physicochemical descriptors, pharmacokinetic-related endpoints, toxicity-related endpoints, and structural alert filters.

## Key Evaluated Properties

Depending on the available model outputs, the analysis included:

- molecular weight
- lipophilicity
- hydrogen-bond donors and acceptors
- topological polar surface area
- Lipinski-related descriptors
- drug-likeness/QED
- absorption-related predictions
- distribution-related predictions
- metabolism-related predictions
- excretion-related predictions
- toxicity-related predictions
- hERG-related predictions
- structural alert filters such as PAINS, BRENK, and NIH

## hERG Assessment

hERG liability was evaluated using more than one computational approach where available.

The NCATS hERG-ML workflow uses multiple machine-learning models and a consensus prediction.

Model disagreement was retained as part of the interpretation rather than treating a single prediction as definitive evidence of safety or cardiotoxicity.

## Interpretation

ADMET and toxicity predictions were used as supporting evidence for candidate prioritization and lead optimization.

Computational toxicity predictions are not equivalent to experimental toxicological measurements.

Predicted favorable ADMET characteristics do not establish safety, while an unfavorable prediction does not by itself establish experimental toxicity.

## Lead Optimization

Selected candidates were further investigated through computational analog design and comparative ADMET/toxicity profiling.

The purpose of this analysis was to explore whether structural modifications could improve predicted liability profiles while retaining favorable predicted binding characteristics.

## Scientific Note

All ADMET, pharmacokinetic, and toxicity predictions in this repository are computational and hypothesis-generating.

Experimental pharmacokinetic, toxicological, electrophysiological, and biological studies are required for definitive assessment.
