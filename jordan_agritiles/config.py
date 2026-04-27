# -*- coding: utf-8 -*-
from pathlib import Path
YEAR = 2025
MONTH = 5
PATCH_SIZE = 2
LON_MIN = 34.95
LON_MAX = 39.25
LAT_MIN = 29.15
LAT_MAX = 33.35
RES_DEG = 0.1
ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
RAW  = DATA / "raw"
DERIVED = DATA / "derived"
GRID = DATA / "grid"
EXPORTS = ROOT / "exports"
MODELS = ROOT / "models"
IMERG_GLOB = str(RAW / "IMERG" / f"{YEAR:04d}-{MONTH:02d}" / "*.nc4")
MOD16_GLOB = str(RAW / "MOD16A2" / f"{YEAR:04d}-{MONTH:02d}" / "*.tif")
SMAP_GLOB  = str(RAW / "SMAP" / f"{YEAR:04d}-{MONTH:02d}" / "*.tif")
NDVI_GLOB  = str(RAW / "NDVI" / f"{YEAR:04d}-{MONTH:02d}" / "*.tif")
GRACE_FILE = str(RAW / "GRACE" / "GRCTellus.JPL.200204_202507.GLO.RL06.3M.MSCNv04CRI.nc")
TILES_PARQUET = DERIVED / f"tiles_0p1deg_{YEAR:04d}-{MONTH:02d}.parquet"
PATCH_CSV     = DERIVED / f"patch_features_{YEAR:04d}-{MONTH:02d}.csv"
MODEL_FILE    = MODELS / "patch_model.joblib"
PRED_JSON     = EXPORTS / f"patch_predictions_{YEAR:04d}-{MONTH:02d}.json"
AREA_SUMMARY  = EXPORTS / f"area_summary_{YEAR:04d}-{MONTH:02d}.csv"
