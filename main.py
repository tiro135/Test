from pathlib import Path
import pandas as pd
from Calcpkg import operation as op
from Calcpkg import geometry as geo

f = pd.read_csv("test_numbers2.txt",sep=r"\s+",header=None, names=["type", "x", "y"])

print(f)

for i, row in f.iterrows():
    if row["type"] == "T":
        print("Triangle Area:", geo.tri(row["x"], row["y"]))

    elif row["type"] == "R":
        print("Area:", geo.squ(row["x"], row["y"]))
        print("Rectangle:", geo.rec(row["x"], row["y"]))