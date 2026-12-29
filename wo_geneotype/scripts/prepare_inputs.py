#!/usr/bin/env python3
# prepare_inputs.py
# Convert raw pedigree.txt and phenotypes.txt into BLUPF90 format

import argparse
import os

import pandas as pd

# Paths
data_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data")
parser = argparse.ArgumentParser(description="Convert raw files into BLUPF90 format")
parser.add_argument("--raw-dir", default=os.path.join(data_dir, "raw"),
                    help="folder with pedigree.txt and phenotypes.txt")
parser.add_argument("--out-dir", default=os.path.join(data_dir, "processed"),
                    help="output folder")
args = parser.parse_args()

ped_file = os.path.join(args.raw_dir, "pedigree.txt")
pheno_file = os.path.join(args.raw_dir, "phenotypes.txt")
out_dir = args.out_dir
out_ped = os.path.join(out_dir, "pedigree.ped")
out_pheno = os.path.join(out_dir, "phenotypes.dat")

# Make output dir
os.makedirs(out_dir, exist_ok=True)


# --- Phenotypes ---
pheno = pd.read_csv(pheno_file, dtype=str, keep_default_na=False, na_filter=False)

expected_cols = ["ID", "t1", "t2", "t3", "t4", "t5"]
pheno = pheno.reindex(columns=expected_cols)

# Replace '.' or missing values with -9999
pheno = pheno.replace(".", "-9999")
pheno = pheno.fillna("-9999")

# Output: always 6 columns, NA = -9999
pheno.to_csv(out_pheno, sep=" ", index=False, header=False)

print("Files written:")
print(" -", out_ped)
print(" -", out_pheno)
