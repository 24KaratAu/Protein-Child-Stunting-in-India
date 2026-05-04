import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# ---------------- LOAD DATA ----------------
df=pd.read_stata('IAKR7EDT/IAKR7EFL.DTA',convert_categoricals=False)

cols=['hw70','v411','v414e','v414f','v414o','v190']
df=df[[c for c in cols if c in df.columns]].copy()

# ---------------- CLEAN ----------------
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

# =====================================================
# 📊 GRAPH 1 — SCATTER (STRIP STYLE)
# =====================================================

sample=df.sample(20000,random_state=1)  # avoid overplotting

x=sample['protein_score'] + np.random.uniform(-0.2,0.2,len(sample))
y=sample['hw70']/100  # convert to real z-score

plt.figure(figsize=(7,5))
plt.scatter(x,y,alpha=0.1)

plt.axhline(y=-2,color='red',linestyle='--',label='Stunting Threshold (-2)')
plt.title('Height-for-Age (Z-score) vs Protein Score')
plt.xlabel('Protein Score (0–4)')
plt.ylabel('Height-for-Age Z-score')

plt.legend()
plt.tight_layout()
plt.savefig('graph_scatter_zscore.png')
plt.close()

# =====================================================
# 📊 GRAPH 2 — SIDE-BY-SIDE BAR (CONTROLLED)
# =====================================================

df_poor=df[df['v190']==1]
df_rich=df[df['v190']==5]

poor=df_poor.groupby('protein_score')['stunted'].mean()
rich=df_rich.groupby('protein_score')['stunted'].mean()

x=np.arange(len(poor.index))

plt.figure(figsize=(7,5))

plt.bar(x-0.2,poor.values,width=0.4,label='Poorest')
plt.bar(x+0.2,rich.values,width=0.4,label='Richest')

plt.xticks(x,poor.index)
plt.xlabel('Protein Score')
plt.ylabel('Proportion Stunted')
plt.title('Stunting by Protein Score (Controlled for Wealth)')

plt.legend()

for i,val in enumerate(poor.values):
    plt.text(i-0.2,val+0.005,f"{val:.2f}",ha='center',fontsize=8)

for i,val in enumerate(rich.values):
    plt.text(i+0.2,val+0.005,f"{val:.2f}",ha='center',fontsize=8)

plt.tight_layout()
plt.savefig('graph_bar_controlled.png')
plt.close()

# =====================================================
# 📊 GRAPH 3 — VARIATION (BOXPLOT)
# =====================================================

plt.figure(figsize=(6,5))

df.boxplot(column='protein_score',by='stunted')

plt.title('Protein Score Distribution by Stunting Status')
plt.suptitle('')
plt.xlabel('Stunted (0 = No, 1 = Yes)')
plt.ylabel('Protein Score')

plt.tight_layout()
plt.savefig('graph_variation.png')
plt.close()

# =====================================================
# 📊 GRAPH 4 — MEAN Z-SCORE BY PROTEIN
# =====================================================

mean_hw70=df.groupby('protein_score')['hw70'].mean()/100

plt.figure(figsize=(6,4))
mean_hw70.plot(marker='o')

plt.title('Mean Height-for-Age Z-score by Protein Score')
plt.xlabel('Protein Score')
plt.ylabel('Average Z-score')

plt.axhline(y=-2,color='red',linestyle='--')

plt.tight_layout()
plt.savefig('graph_mean_zscore.png')
plt.close()