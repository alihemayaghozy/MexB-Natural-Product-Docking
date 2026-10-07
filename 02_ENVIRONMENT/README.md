# Computational Environment

## Operating Environment

The project was developed and executed under WSL2 using Ubuntu 24.04.

## Conda Environment

The primary computational environment used for the docking workflow was a Conda environment named:

`docking`

Additional specialized computational analyses were performed in dedicated environments where required.

## Main Software

The workflow used several computational chemistry and cheminformatics tools, including:

- GNINA
- AutoDock-GPU
- AutoGrid
- Open Babel
- RDKit
- CDPKit
- PyMOL

## Docking Software

GNINA version 1.3.2 was used for molecular docking and CNN-based rescoring.

AutoDock-GPU was also used during docking-method development and validation.

## Hardware

The computational workstation included an NVIDIA Quadro T1000 GPU.

GPU acceleration was used for computationally intensive docking and machine-learning workflows where supported.

## Reproducibility

Software versions, scripts, input structures, and selected computational outputs are documented throughout the repository.

Large executables, external model repositories, raw databases, and temporary computational files are intentionally excluded from version control.

## External Models

The NCATS hERG-ML repository was used for computational hERG liability assessment.

The external model repository is not duplicated inside this Git repository.

Only the relevant inputs, predictions, and validation outputs are retained as project results.

## Scientific Note

Computational predictions depend on the underlying software, models, input structures, and parameters.

They should therefore be interpreted as reproducible computational evidence rather than experimental measurements.
