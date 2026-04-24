import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df = pd.read_stata('IAKR7EDT/IAKR7EFL.DTA', convert_categoricals=False)

cols_needed=['hw70','v411','v414e','v414f','v414o']
df=df[[c for c in cols_needed if c in df.columns]].copy()

df['hw70']=pd.to_numeric(df['hw70'],errors='coerce')
df.loc[df['hw70']>=9990,'hw70']=np.nan

df['stunted']=(df['hw70']<-200).astype(int)

protein_cols=['v411','v414e','v414f','v414o']

for col in protein_cols:
    df[col]=pd.to_numeric(df[col],errors='coerce')
    df[col]=df[col].replace(8,np.nan)
    df.loc[~df[col].isin([0,1]),col]=np.nan

df=df.dropna(subset=['hw70'])

df[protein_cols]=df[protein_cols].fillna(0)

df['protein_score']=df[protein_cols].sum(axis=1)

stunting_by_score=df.groupby('protein_score')['stunted'].mean()
print(stunting_by_score)

plt.figure()
stunting_by_score.plot(kind='bar')
plt.xlabel('Protein Score')
plt.ylabel('Proportion Stunted')
plt.title('Protein Intake vs Stunting')
plt.tight_layout()
plt.savefig('stunting_plot.png')

for col in protein_cols:
    print(col)
    print(df.groupby(col)['stunted'].mean())