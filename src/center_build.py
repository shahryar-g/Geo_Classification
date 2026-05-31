import pandas as pd
import numpy as np
import geopandas as gpd
#--------------------------------------------------------


def cluster_center(df, PREFIX_COL, LAT_COL, LON_COL):

    results = []

    for prefix, group in df.groupby(PREFIX_COL):

        # Skip tiny groups
        if len(group) < 5:
            continue

        # ----------------------------------------------
        # Robust center (median)
        # ----------------------------------------------
        med_lat = group[LAT_COL].median()
        med_lon = group[LON_COL].median()

        # ----------------------------------------------
        # Distance from median center
        # ----------------------------------------------
        dist = np.sqrt(
            (group[LAT_COL] - med_lat) ** 2 +
            (group[LON_COL] - med_lon) ** 2
        )

        # ----------------------------------------------
        # Keep central 95%
        # ----------------------------------------------
        threshold = dist.quantile(0.95)

        group95 = group.loc[dist <= threshold]

        # ----------------------------------------------
        # Final centroid
        # ----------------------------------------------
        centroid_lat = group95[LAT_COL].mean()
        centroid_lon = group95[LON_COL].mean()

        results.append({
            "postal_prefix": prefix,
            "n_points": len(group),
            "n_used": len(group95),
            "centroid_lat": centroid_lat,
            "centroid_lon": centroid_lon,
        })


    centroids = pd.DataFrame(results)

    centroids = gpd.GeoDataFrame(
        centroids,
        geometry=gpd.points_from_xy(
            centroids["centroid_lon"],
            centroids["centroid_lat"]
        ),
        crs="EPSG:4326"
    )

    return centroids

