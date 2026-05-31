import pandas as pd
from src.polig_converter import get_centroid


#--------------------------------------------------------


def raw_cleaning(FILE_PATH_RAW,n_prefix):

    #--------------------------------------------------------
    raw = pd.read_parquet(FILE_PATH_RAW)
    #--------------------------------------------------------
    raw = raw.drop_duplicates(subset='buildingid', keep='first')
    raw['prefix'] = raw['postalcode'].astype(str).str[:n_prefix]
    #--------------------------------------------------------

    raw[["lon", "lat"]] = raw["parcel"].apply(get_centroid).apply(pd.Series)

    return raw

