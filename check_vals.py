import pandas as pd
df = pd.read_stata('IAKR7EDT/IAKR7EFL.DTA', convert_categoricals=False)
cols = ['v411', 'v414e', 'v414f', 'v414h']
for c in cols:
    if c in df.columns:
        print(f"--- {c} ---")
        print(df[c].value_counts(dropna=False))
