import pandas as pd

reader = pd.io.stata.StataReader("IAKR7EDT/IAKR7EFL.DTA")
labels = reader.variable_labels()

print(labels['v190'])
print(labels['v106'])
print(labels['v025'])
print(labels['b8'])
print(labels['b4'])