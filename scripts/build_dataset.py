import pandas as pd, numpy as np, pathlib, json
root=pathlib.Path.home()/"workspace/exoplanet-dataset-2026-12-29"
df=pd.read_csv(root/"data/raw_pscomppars.csv")
rename={"pl_name":"planet_name","hostname":"host_star","sy_snum":"num_stars","sy_pnum":"num_planets","discoverymethod":"discovery_method","disc_year":"discovery_year","disc_facility":"discovery_facility","pl_orbper":"orbital_period_days","pl_orbsmax":"semi_major_axis_au","pl_rade":"radius_earth","pl_bmasse":"mass_earth","pl_eqt":"equilibrium_temp_k","st_teff":"star_temp_k","st_rad":"star_radius_solar","st_mass":"star_mass_solar","st_met":"star_metallicity_dex","sy_dist":"distance_pc","ra":"ra_deg","dec":"dec_deg"}
df=df.rename(columns=rename)
df=df.drop_duplicates(subset=["planet_name"]).sort_values("planet_name").reset_index(drop=True)
for c in df.columns:
    if c not in ["planet_name","host_star","discovery_method","discovery_facility"]:
        df[c]=pd.to_numeric(df[c],errors="coerce")
# derived, labelled as derived in card
df["log_orbital_period_days"]=np.log10(df["orbital_period_days"].where(df["orbital_period_days"]>0))
df["log_radius_earth"]=np.log10(df["radius_earth"].where(df["radius_earth"]>0))
df["log_mass_earth"]=np.log10(df["mass_earth"].where(df["mass_earth"]>0))
df["distance_ly"]=df["distance_pc"]*3.26156
def rclass(r):
    if pd.isna(r): return None
    if r<1.25: return "earth-size"
    if r<2: return "super-earth"
    if r<4: return "sub-neptune"
    if r<10: return "neptune-size"
    return "jupiter-size"
df["radius_class"]=df["radius_earth"].apply(rclass)
# deterministic split stratified by discovery_method where possible via shuffle within groups
rng=np.random.default_rng(42)
test_idx=[]
for _,g in df.groupby("discovery_method",dropna=False):
    idx=g.index.to_numpy(); rng.shuffle(idx)
    n=max(1,int(round(len(idx)*0.2))) if len(idx)>1 else 0
    test_idx.extend(idx[:n].tolist())
test=df.loc[sorted(test_idx)].reset_index(drop=True)
train=df.drop(index=test_idx).reset_index(drop=True)
df.to_csv(root/"data/all.csv",index=False)
train.to_csv(root/"data/train.csv",index=False)
test.to_csv(root/"data/test.csv",index=False)
try:
    df.to_parquet(root/"data/all.parquet",index=False); train.to_parquet(root/"data/train.parquet",index=False); test.to_parquet(root/"data/test.parquet",index=False); parquet=True
except Exception as e:
    parquet=str(e)
stats={"rows_all":len(df),"rows_train":len(train),"rows_test":len(test),"columns":list(df.columns),"missing_pct":{c:round(float(df[c].isna().mean()*100),2) for c in df.columns},"discovery_methods":df["discovery_method"].value_counts(dropna=False).to_dict(),"discovery_year_min":int(df["discovery_year"].min()),"discovery_year_max":int(df["discovery_year"].max()),"parquet":parquet}
(root/"data/stats.json").write_text(json.dumps(stats,indent=2,default=str))
print(json.dumps(stats,indent=2,default=str))
