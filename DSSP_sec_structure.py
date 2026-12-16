# -*- coding: utf-8 -*-
"""
Created on Thu Aug  3 20:28:26 2023

@author: Mohammad
"""
from Bio.PDB import PDBParser
from Bio.PDB.DSSP import DSSP

def calculate_secondary_structure_percentage(pdb_file):
    parser = PDBParser(QUIET=True)
    structure = parser.get_structure('protein', pdb_file)
    model = structure[0]

    # Calculate DSSP secondary structure assignments
    dssp = DSSP(model, pdb_file)

    total_residues = 0
    helix_count = 0
    strand_count = 0
    coil_count = 0

    for ss in dssp:
        total_residues += 1
        if ss[2] == 'H':
            helix_count += 1
        elif ss[2] == 'E':
            strand_count += 1
        else:
            coil_count += 1

    helix_percentage = (helix_count / total_residues) * 100
    strand_percentage = (strand_count / total_residues) * 100
    coil_percentage = (coil_count / total_residues) * 100

    return helix_percentage, strand_percentage, coil_percentage

# Replace 'your_pdb_file.pdb' with the path to your .pdb file
pdb_file = '1ZRT.pdb'
helix_percentage, strand_percentage, coil_percentage = calculate_secondary_structure_percentage(pdb_file)

print(f"Helix percentage: {helix_percentage:.2f}%")
print(f"Strand percentage: {strand_percentage:.2f}%")
print(f"Coil percentage: {coil_percentage:.2f}%")

