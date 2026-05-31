
from shapely import wkb
import ast
import geopandas as gpd

def get_centroid(wkb_value):
    if isinstance(wkb_value, str):
        wkb_value = ast.literal_eval(wkb_value)

    geom = wkb.loads(wkb_value)
    c = geom.centroid
    return c.x, c.y

def get_centroid_standard(df):

    gdf = gpd.GeoDataFrame(
        df,
        geometry=gpd.points_from_xy(df.lon, df.lat),
        crs="EPSG:4326"
    )

    gdf = gdf.to_crs("EPSG:3857")
    return gdf