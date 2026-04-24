import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df=pd.read_stata('IAKR7EDT/IAKR7EFL.DTA',convert_categoricals=False)

cols=['hw70','v411','v414e','v414f','v414o','v190']
df=df[[c for c in cols if c in df.columns]].copy()

df['hw70']=pd.to_numeric(df['hw70'],errors='coerce')
df.loc[df['hw70']>=9990,'hw70']=np.nan

df['stunted']=(df['hw70']<-200).astype(int)

protein_cols=['v411','v414e','v414f','v414o']

for col in protein_cols:
    df[col]=pd.to_numeric(df[col],errors='coerce')
    df[col]=df[col].replace(8,np.nan)
    df.loc[~df[col].isin([0,1]),col]=np.nan

df=df.dropna(subset=['hw70','v190'])

df[protein_cols]=df[protein_cols].fillna(0)

df['protein_score']=df[protein_cols].sum(axis=1)

stunting_by_score=df.groupby('protein_score')['stunted'].mean()

plt.figure(figsize=(6,4))

bars=stunting_by_score.plot(kind='bar')

plt.title('Stunting does NOT decrease with Protein Intake',fontsize=12)
plt.xlabel('Protein Score')
plt.ylabel('Proportion Stunted')

plt.xticks(rotation=0)

# Add value labels on bars
for i,val in enumerate(stunting_by_score):
    plt.text(i,val+0.002,f"{val:.2f}",ha='center')

plt.tight_layout()
plt.savefig('graph1_final.png')
plt.show()

df_poor=df[df['v190']==1]
df_rich=df[df['v190']==5]

poor=df_poor.groupby('protein_score')['stunted'].mean()
rich=df_rich.groupby('protein_score')['stunted'].mean()

plt.figure(figsize=(6,4))

plt.plot(poor.index,poor.values,marker='o',linewidth=2,label='Poorest')
plt.plot(rich.index,rich.values,marker='o',linewidth=2,label='Richest')

plt.title('Wealth Matters More Than Protein',fontsize=12)
plt.xlabel('Protein Score')
plt.ylabel('Proportion Stunted')

plt.legend()

# Add point labels
for x,y in zip(poor.index,poor.values):
    plt.text(x,y+0.003,f"{y:.2f}",ha='center',fontsize=8)

for x,y in zip(rich.index,rich.values):
    plt.text(x,y-0.01,f"{y:.2f}",ha='center',fontsize=8)

plt.tight_layout()
plt.savefig('graph2_final.png')
plt.show()

plt.show()