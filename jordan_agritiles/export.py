import json
import numpy as np
import pandas as pd
import joblib
from .config import PATCH_SIZE, MODEL_FILE, PRED_JSON, AREA_SUMMARY

def infer_and_export(df_patches: pd.DataFrame):
    X = df_patches[[
        'rain_mm_mean','et_mm_mean','wb_mm_mean',
        'sm_vwc_mean','ndvi_mean','grace_cm_mean'
    ]].copy()
    X = X.fillna(X.median(numeric_only=True))
    clf = joblib.load(MODEL_FILE)
    proba = clf.predict_proba(X)
    pred = proba.argmax(axis=1)
    conf = proba.max(axis=1)

    items = {}
    for i, r in df_patches.iterrows():
        key = f"{int(r.ix_base)}_{int(r.iy_base)}_{int(PATCH_SIZE)}"
        items[key] = {
            'ix': int(r.ix_base),
            'iy': int(r.iy_base),
            'patch_size': int(PATCH_SIZE),
            'pred_class': int(pred[i]),
            'score': float(conf[i]),
            'wb_mm': float(r.get('wb_mm_mean')) if pd.notna(r.get('wb_mm_mean')) else None,
            'sm_vwc': float(r.get('sm_vwc_mean')) if pd.notna(r.get('sm_vwc_mean')) else None,
            'ndvi': float(r.get('ndvi_mean')) if pd.notna(r.get('ndvi_mean')) else None,
        }

    PRED_JSON.parent.mkdir(parents=True, exist_ok=True)
    with open(PRED_JSON, 'w', encoding='utf-8') as f:
        json.dump(items, f, ensure_ascii=False)

    area_df = df_patches[[
        'ix_base','iy_base','rain_mm_mean','et_mm_mean','wb_mm_mean',
        'sm_vwc_mean','ndvi_mean','grace_cm_mean'
    ]].copy()
    area_df['pred_class'] = pred
    area_df.to_csv(AREA_SUMMARY, index=False)

    return PRED_JSON, AREA_SUMMARY
