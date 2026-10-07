from rdkit import Chem
from rdkit.Chem import Descriptors, Crippen, Lipinski, rdMolDescriptors

smi = "COc1cc(/C=C\\C(=O)O[C@H]2C[C@H]3C[C@H](OC(=O)c4ccccc4)[C@@H](C2)N3C)cc(OC)c1OC"

m = Chem.MolFromSmiles(smi)

print("="*70)
print("CNP0310590.1 — ORIGINAL LEAD BASELINE")
print("="*70)

print("SMILES      :", Chem.MolToSmiles(m, isomericSmiles=True))
print("InChIKey    :", Chem.MolToInchiKey(m))
print("Formula     :", rdMolDescriptors.CalcMolFormula(m))
print("MW          :", round(Descriptors.MolWt(m),3))
print("logP        :", round(Crippen.MolLogP(m),3))
print("TPSA        :", round(rdMolDescriptors.CalcTPSA(m),3))
print("HBA         :", Lipinski.NumHAcceptors(m))
print("HBD         :", Lipinski.NumHDonors(m))
print("RotB        :", Lipinski.NumRotatableBonds(m))
print("Aromatic    :", Lipinski.NumAromaticRings(m))
print("Stereo      :", len(Chem.FindMolChiralCenters(m, includeUnassigned=True)))

print("\nIMPORTANT:")
print("This molecule is the ORIGINAL parent lead.")
print("Do not overwrite the original CNP0310590.1 files.")
