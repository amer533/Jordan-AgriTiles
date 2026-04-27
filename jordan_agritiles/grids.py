import numpy as np
import geopandas as gpd
from shapely.geometry import box
from .config import LON_MIN, LON_MAX, LAT_MIN, LAT_MAX, RES_DEG, GRID

def make_grid_geodataframe():
    xs = np.arange(LON_MIN, LON_MAX + 1e-9, RES_DEG)
    ys = np.arange(LAT_MIN, LAT_MAX + 1e-9, RES_DEG)
    cells = []
    for iy in range(len(ys)-1):
        for ix in range(len(xs)-1):
            x0, x1 = xs[ix], xs[ix+1]
            y0, y1 = ys[iy], ys[iy+1]
            geom = box(x0, y0, x1, y1)
            cells.append((ix, iy, geom))
    gdf = gpd.GeoDataFrame(cells, columns=['ix','iy','geometry'], crs='EPSG:4326')
    return gdf

def save_grid_if_missing():
    path = GRID / 'jordan_grid_0p1deg.geojson'
    path.parent.mkdir(parents=True, exist_ok=True)
    if not path.exists():
        gdf = make_grid_geodataframe()
        gdf.to_file(path, driver='GeoJSON')
    return path
