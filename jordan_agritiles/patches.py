import pandas as pd
from .config import PATCH_SIZE, TILES_PARQUET, PATCH_CSV

def build_patches(df_tiles: pd.DataFrame, patch_size: int = PATCH_SIZE) -> pd.DataFrame:
    def snap(v, s): return v - (v % s)
    df = df_tiles.copy()
    df['ix0'] = df['ix'].apply(lambda v: snap(v, patch_size))
    df['iy0'] = df['iy'].apply(lambda v: snap(v, patch_size))
    feats = ['rain_mm','et_mm','wb_mm','sm_vwc_mean','ndvi_mean','grace_cm']
    agg = {f: ['mean','std'] for f in feats}
    g = df.groupby(['ix0','iy0']).agg(agg)
    g.columns = ['_'.join(c).replace('__','_') for c in g.columns.ravel()]
    g = g.reset_index().rename(columns={'ix0':'ix_base','iy0':'iy_base'})
    g['patch_size'] = patch_size
    PATCH_CSV.parent.mkdir(parents=True, exist_ok=True)
    g.to_csv(PATCH_CSV, index=False)
    return g
