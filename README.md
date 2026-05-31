# Geo Classification

This repository builds representative geographic centers for postal-code prefixes from parcel-level building data.

The current workflow reads a raw parquet dataset, extracts parcel centroids from geometry stored as WKB, groups records by postal prefix, and computes a robust center for each prefix after trimming outliers.

## What the project does

The codebase is organized around three processing steps:

1. Clean the raw dataset and derive a postal-code prefix.
2. Convert parcel geometries into longitude/latitude points.
3. Compute a cluster center for each postal prefix.

The notebook at `notebooks/operation.ipynb` demonstrates the full end-to-end flow.

## Repository structure

```text
src/
  clean.py             Load and clean the raw parquet file
  polig_converter.py   Convert parcel geometry into point coordinates
  center_build.py      Build robust centroid points by postal prefix
notebooks/
  operation.ipynb      Example execution workflow
data/
  raw/                 Local input data (ignored by Git)
outputs/               Local generated outputs (ignored by Git)
```

## Processing logic

### 1. Raw cleaning

`src/clean.py`:

- reads the raw parquet file with pandas
- removes duplicate `buildingid` rows
- creates a `prefix` column from the first `n_prefix` digits of `postalcode`
- extracts `lon` and `lat` from the parcel geometry

### 2. Geometry conversion

`src/polig_converter.py`:

- decodes WKB parcel geometry using `shapely`
- computes the centroid of each parcel
- provides a helper to build a GeoDataFrame and project it to `EPSG:3857`

### 3. Prefix centroid generation

`src/center_build.py`:

- groups rows by postal prefix
- skips groups with fewer than 5 records
- uses the median latitude/longitude as a robust provisional center
- removes the outer 5% of points by distance from that center
- averages the remaining points to produce the final centroid

## Inputs

The notebook currently expects a parquet file at:

```text
data/raw/postalcode_database_semnan_county.parquet
```

This file is intentionally ignored by Git and should stay local.

Expected fields in the raw parquet include:

- `buildingid`
- `postalcode`
- `parcel`

`parcel` should contain WKB geometry that can be decoded by `shapely.wkb.loads`.

## Outputs

Running the notebook produces parquet outputs such as:

- `outputs/postal_prefix.parquet`
- `outputs/postal_prefix_centroids.parquet`

These outputs are generated artifacts and are intentionally ignored by Git.

## How to run

Install the required Python dependencies in your environment:

```bash
pip install pandas numpy geopandas shapely pyarrow jupyter
```

Then run the notebook:

```bash
jupyter notebook notebooks/operation.ipynb
```

The notebook currently uses `prefix_classfy = 4`, which means centroids are built for the first 4 digits of each postal code.

## Notes

- `src/config.py` is currently unused.
- The notebook is the primary execution entrypoint in the current version.
- Raw data and generated outputs are excluded from version control so the repository only contains code and workflow documentation.
