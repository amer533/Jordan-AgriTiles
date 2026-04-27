import glob
import numpy as np
import pandas as pd
import geopandas as gpd
import xarray as xr
import rioxarray  # noqa
from .config import IMERG_GLOB, MOD16_GLOB, SMAP_GLOB, NDVI_GLOB, GRACE_FILE, TILES_PARQUET
from .grids import save_grid_if_missing

def _grid_centroids():
    grid_path = save_grid_if_missing()
    gdf = gpd.read_file(grid_path)
    gdf['centroid'] = gdf.geometry.centroid
    gdf['lon'] = gdf['centroid'].x
    gdf['lat'] = gdf['centroid'].y
    return gdf[['ix','iy','lon','lat','geometry']]

def _open_geo(p):
    return xr.open_rasterio(p) if p.lower().endswith(('.tif','.tiff')) else xr.open_dataset(p)

def _apply_scale_guess(var_name, arr):
    a = arr
    if 'ndvi' in var_name.lower():
        try:
            v = a.values
            if np.nanmedian(v) > 1.5:
                a = a * 0.0001
        except Exception:
            pass
    return a

def _sample_stack(paths, lon, lat, reducer='mean', time_sum=False):
    vals = []
    for p in paths:
        try:
            ds = _open_geo(p)
        except Exception:
            continue
        try:
            if 'band' in ds.dims:
                a = ds.squeeze().rio.reproject('EPSG:4326')
                v = a.sel(x=lon, y=lat, method='nearest').values.item()
            else:
                var = list(ds.data_vars)[0]
                a = ds[var]
                a = _apply_scale_guess(var, a)
                if 'time' in a.dims and time_sum:
                    a = a.sum('time', skipna=True)
                v = a.sel(lon=lon, lat=lat, method='nearest').values.item()
            vals.append(v)
        except Exception:
            continue
    if len(vals)==0:
        return np.nan
    arr = np.array(vals, dtype=float)
    if reducer=='mean':
        return float(np.nanmean(arr))
    elif reducer=='sum':
        return float(np.nansum(arr))
    else:
        return float(np.nanmean(arr))

def collect_tiles():
    grid = _grid_centroids()
    imerg_files = sorted(glob.glob(IMERG_GLOB))
    mod16_files = sorted(glob.glob(MOD16_GLOB))
    smap_files  = sorted(glob.glob(SMAP_GLOB))
    ndvi_files  = sorted(glob.glob(NDVI_GLOB))

    rows = []
    for _, r in grid.iterrows():
        lon, lat = float(r.lon), float(r.lat)
        rain_mm = _sample_stack(imerg_files, lon, lat, reducer='sum', time_sum=True)
        et_mm   = _sample_stack(mod16_files, lon, lat, reducer='mean')
        wb_mm   = np.nan if (np.isnan(rain_mm) or np.isnan(et_mm)) else (rain_mm - et_mm)
        sm_vwc  = _sample_stack(smap_files,  lon, lat, reducer='mean')
        ndvi    = _sample_stack(ndvi_files,  lon, lat, reducer='mean')
        grace   = np.nan
        try:
            ds = xr.open_dataset(GRACE_FILE)
            var = list(ds.data_vars)[0]
            arr = ds[var]
            if 'time' in arr.dims:
                arr = arr.isel(time=slice(-3,None)).mean('time', skipna=True)
            grace = arr.sel(lon=lon, lat=lat, method='nearest').values.item()
            grace = float(grace)
        except Exception:
            pass

        rows.append((int(r.ix), int(r.iy), rain_mm, et_mm, wb_mm, sm_vwc, ndvi, grace))

    df = pd.DataFrame(rows, columns=['ix','iy','rain_mm','et_mm','wb_mm','sm_vwc_mean','ndvi_mean','grace_cm'])
    TILES_PARQUET.parent.mkdir(parents=True, exist_ok=True)
    df.to_parquet(TILES_PARQUET, index=False)
    return df
