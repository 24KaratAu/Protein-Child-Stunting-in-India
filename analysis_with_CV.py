import pandas as pd

df = pd.read_stata('IAKR7EDT/IAKR7EFL.DTA', convert_categoricals=False)

cols=['hw70','v411','v414e','v414f','v414o','v190']
df=df[[c for c in cols if c in df.columns]].copy()

df['hw70']=pd.to_numeric(df['hw70'],errors='coerce')
df.loc[df['hw70']>=9990,'hw70']=None

df['stunted']=(df['hw70']<-200).astype(int)

protein_cols=['v411','v414e','v414f','v414o']

for col in protein_cols:
    df[col]=pd.to_numeric(df[col],errors='coerce')
    df[col]=df[col].replace(8,None)
    df.loc[~df[col].isin([0,1]),col]=None

df=df.dropna(subset=['hw70','v190'])

df[protein_cols]=df[protein_cols].fillna(0)

df['protein_score']=df[protein_cols].sum(axis=1)

result=df.groupby(['v190','protein_score'])['stunted'].mean()

print(result)