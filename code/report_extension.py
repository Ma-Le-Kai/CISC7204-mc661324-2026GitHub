"""Reproduce additional report checks and print-ready figures from frozen data."""
from pathlib import Path
import json, hashlib, platform, sys
import numpy as np
import pandas as pd
import scipy
from scipy import stats
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'report_results'
OUT.mkdir(exist_ok=True)
d = pd.read_csv(ROOT / 'data/macao_tourism_gdp_clean.csv').sort_values('year').reset_index(drop=True)
assert d.year.tolist() == list(range(2000, 2025))
assert d[['arrivals', 'gdp_pc']].notna().all().all()
assert (d[['arrivals', 'gdp_pc']] > 0).all().all()
for base, idx, yoy in [('arrivals','arrivals_index','arrivals_yoy'),('gdp_pc','gdp_index','gdp_yoy')]:
    assert np.allclose(d[idx], d[base] / d[base].iloc[0] * 100)
    assert np.allclose(d[yoy].iloc[1:], d[base].pct_change().iloc[1:] * 100)
    assert pd.isna(d[yoy].iloc[0])
extract_checks = {}
for f in sorted((ROOT/'data/source_extracts').glob('*.csv')):
    s = pd.read_csv(f)
    # Source extracts supplied by the project use year and one measure.
    measure = 'arrivals' if 'arrivals' in f.name else 'gdp_pc'
    numeric = [c for c in s.columns if c != 'year' and pd.api.types.is_numeric_dtype(s[c])]
    if 'year' in s and numeric:
        merged = d[['year',measure]].merge(s[['year',numeric[-1]]], on='year',validate='one_to_one',suffixes=('_clean','_extract'))
        cols = [c for c in merged.columns if c != 'year']
        assert len(merged)==25 and np.allclose(merged[cols[0]],merged[cols[1]])
        extract_checks[f.name] = '25 years matched'
    else:
        extract_checks[f.name] = 'schema needs manual review'

rng = np.random.default_rng(661324)
def rec(x,y):
    x,y=np.asarray(x,float),np.asarray(y,float)
    ix=rng.integers(0,len(x),(10000,len(x)))
    xx,yy=x[ix],y[ix]
    xx=xx-xx.mean(axis=1,keepdims=True); yy=yy-yy.mean(axis=1,keepdims=True)
    boot=(xx*yy).sum(axis=1)/np.sqrt((xx*xx).sum(axis=1)*(yy*yy).sum(axis=1))
    lo,hi=np.nanpercentile(boot,[2.5,97.5])
    return dict(n=len(x),pearson=float(stats.pearsonr(x,y).statistic),spearman=float(stats.spearmanr(x,y).statistic),iid_percentile95=[float(lo),float(hi)])

pre=d[d.year<2020]; growth=d.dropna(subset=['arrivals_yoy','gdp_yoy']);gp=growth[growth.year<2020]
corr={'full_levels':rec(d.arrivals,d.gdp_pc),'pre_levels':rec(pre.arrivals,pre.gdp_pc),'full_growth':rec(growth.arrivals_yoy,growth.gdp_yoy),'pre_growth':rec(gp.arrivals_yoy,gp.gdp_yoy)}
sens={}
for name,mask in [('exclude_2020_2022',~d.year.between(2020,2022)),('drop_2020',d.year!=2020),('drop_2023',d.year!=2023)]:
    z=d[mask];sens[name+'_levels']=rec(z.arrivals,z.gdp_pc)
    # Growth is calculated on consecutive original years BEFORE excluding rows.
    z=z.dropna(subset=['arrivals_yoy','gdp_yoy']);sens[name+'_growth']=rec(z.arrivals_yoy,z.gdp_yoy)
for name,z in [('full',d),('pre',pre)]:
    sens[name+'_first_difference']=rec(z.arrivals.diff().dropna(),z.gdp_pc.diff().dropna())
x=np.log(d.arrivals.to_numpy());y=np.log(d.gdp_pc.to_numpy());slope=float(np.polyfit(x,y,1)[0])
ix=rng.integers(0,len(d),(10000,len(d)));xx=x[ix];yy=y[ix];xx=xx-xx.mean(1,keepdims=True);yy=yy-yy.mean(1,keepdims=True)
bs=(xx*yy).sum(1)/(xx*xx).sum(1)
base=d[d.year==2019].iloc[0]
recovery=[dict(year=int(r.year),arrivals_pct=float(r.arrivals/base.arrivals*100),gdp_pct=float(r.gdp_pc/base.gdp_pc*100)) for r in d[d.year>=2023].itertuples()]
result=dict(seed=661324,resamples=10000,bootstrap_assumption='Independent paired rows; not dependence-adjusted or causal',validation=dict(rows=25,years='2000-2024',core_missing=0,derived_columns='recomputed and matched',extracts=extract_checks),correlations=corr,sensitivity=sens,log_slope=slope,log_slope_iid95=np.percentile(bs,[2.5,97.5]).tolist(),ten_pct_association=(1.1**slope-1)*100,recovery=recovery,versions=dict(python=platform.python_version(),numpy=np.__version__,pandas=pd.__version__,scipy=scipy.__version__,matplotlib=matplotlib.__version__))
(OUT/'report_checks.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
(OUT/'descriptive.csv').write_text(d[['arrivals','gdp_pc','arrivals_yoy','gdp_yoy']].describe().to_csv(),encoding='utf-8')
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'axes.spines.top':False,'axes.spines.right':False,'axes.titleweight':'bold','savefig.dpi':200})
B,O,G='#0072B2','#D55E00','#718079'
def save(fig,name):
    fig.savefig(OUT/name,bbox_inches='tight',facecolor='white');plt.close(fig)
fig,ax=plt.subplots(2,1,figsize=(7,5.5),layout='constrained')
ax[0].plot(d.year,d.arrivals_index,color=B,label='Overnight tourist arrivals');ax[0].plot(d.year,d.gdp_index,color=O,label='Real GDP per capita');ax[0].set(ylabel='Index (2000 = 100)',title='Relative paths differ before the pandemic');ax[0].legend(fontsize=8,loc='upper left');ax[0].axvspan(2020,2022,color='grey',alpha=.12)
for mask,color,label in [(d.year<2020,B,'2000-2019'),(d.year.between(2020,2022),O,'2020-2022'),(d.year>2022,G,'2023-2024')]:
    ax[1].scatter(d.loc[mask,'arrivals']/1e6,d.loc[mask,'gdp_pc']/1000,color=color,label=label,s=24)
ax[1].set(xlabel='Overnight tourist arrivals (million trips)',ylabel='GDP per capita (thousand\nconstant 2021 international $)',title='Levels: full-sample Pearson r = 0.819, n = 25');ax[1].legend(fontsize=8)
save(fig,'report_fig1.png')
fig,ax=plt.subplots(figsize=(7,3.6),layout='constrained')
for z,col,label in [(gp,B,'2001-2019'),(growth[growth.year.between(2020,2022)],O,'2020-2022'),(growth[growth.year>=2023],G,'2023-2024')]:
    ax.scatter(z.arrivals_yoy,z.gdp_yoy,color=col,label=label,s=36)
for year in [2020,2022,2023]:
    r=growth[growth.year==year].iloc[0];ax.annotate(str(year),(r.arrivals_yoy,r.gdp_yoy),xytext=(5,5),textcoords='offset points',fontsize=9)
ax.axhline(0,color='grey',lw=.6);ax.axvline(0,color='grey',lw=.6);ax.set(xlabel='Arrivals year-on-year change (%)',ylabel='GDP per capita year-on-year change (%)',title='Growth: full r = 0.795; pre-2020 r = 0.559');ax.legend(fontsize=8)
save(fig,'report_fig2.png')
fig,ax=plt.subplots(figsize=(7,3.5),layout='constrained');vals=[recovery[-1]['arrivals_pct'],recovery[-1]['gdp_pct']]
bars=ax.bar(['Overnight tourist\narrivals','Real GDP\nper capita'],vals,color=[B,O],width=.5);ax.set(ylim=(0,113),ylabel='2024 level as % of own 2019 level',title='2024 recovery remains below 2019');ax.axhline(100,color=G,linestyle='--',lw=1);ax.text(1.25,101,'2019 = 100%',ha='right',fontsize=9)
for b,v in zip(bars,vals):ax.text(b.get_x()+b.get_width()/2,v+2,f'{v:.1f}%',ha='center',weight='bold')
ax.text(.5,47,'Gap = 2.4 percentage points',ha='center',fontsize=11)
save(fig,'report_fig3.png')
fig,ax=plt.subplots(figsize=(7,3.5),layout='constrained');keys=list(corr);loc=np.arange(4)
for off,measure,col,label in [(-.18,'pearson',B,'Pearson r'),(.18,'spearman',O,'Spearman rho')]:
    vals=[corr[k][measure] for k in keys];bars=ax.bar(loc+off,vals,width=.34,color=col,label=label)
    for b,v in zip(bars,vals):ax.text(b.get_x()+b.get_width()/2,v+.015,f'{v:.3f}',ha='center',fontsize=8)
ax.set(ylim=(0,1.03),ylabel='Correlation',title='Sample and transformation change the comparison',xticks=loc,xticklabels=['Full levels\nn=25','Pre levels\nn=20','Full growth\nn=24','Pre growth\nn=19']);ax.legend(loc='upper right',fontsize=8)
save(fig,'report_fig4.png')
hashes={str(f.relative_to(ROOT)).replace('\\','/'):hashlib.sha256(f.read_bytes()).hexdigest() for f in [ROOT/'data/macao_tourism_gdp_clean.csv',ROOT/'code/analysis.py',Path(__file__)]}
(OUT/'sha256.json').write_text(json.dumps(hashes,indent=2),encoding='utf-8')
print(json.dumps(result,indent=2))
