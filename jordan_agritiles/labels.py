import pandas as pd

def quantile_norm(s: pd.Series):
    return s.rank(method='average') / len(s)

def weak_score(df: pd.DataFrame) -> pd.Series:
    wb_n = quantile_norm(df['wb_mm_mean'])
    sm_n = quantile_norm(df['sm_vwc_mean'])
    nv_n = quantile_norm(df['ndvi_mean'])
    return 0.4*wb_n + 0.3*sm_n + 0.3*nv_n

def make_tertile_labels(df: pd.DataFrame) -> pd.Series:
    s = weak_score(df)
    q1, q2 = s.quantile([0.3333, 0.6667]).values
    y = (s >= q2).astype(int)*2
    y[(s < q2) & (s >= q1)] = 1
    y[s < q1] = 0
    key = ['wb_mm_mean','sm_vwc_mean','ndvi_mean']
    bad = df[key].isna().sum(axis=1) > 0
    y[bad] = -1
    return y
