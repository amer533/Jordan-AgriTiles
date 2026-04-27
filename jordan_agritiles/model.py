import pandas as pd
import joblib
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report
from .config import MODEL_FILE

def train_rf(df_patches: pd.DataFrame, y):
    X = df_patches[[
        'rain_mm_mean','et_mm_mean','wb_mm_mean',
        'sm_vwc_mean','ndvi_mean','grace_cm_mean'
    ]].copy()
    mask = (y >= 0)
    X = X[mask]
    y = y[mask]
    X = X.fillna(X.median(numeric_only=True))
    Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.25, random_state=42, stratify=y)
    clf = RandomForestClassifier(n_estimators=300, max_depth=None, min_samples_leaf=2, random_state=42, n_jobs=-1)
    clf.fit(Xtr, ytr)
    print(classification_report(yte, clf.predict(Xte), digits=3))
    joblib.dump(clf, MODEL_FILE)
    return clf
