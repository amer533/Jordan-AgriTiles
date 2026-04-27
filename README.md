# Jordan AgriTiles

Jordan AgriTiles is a geospatial data science project focused on generating agricultural grid-based features for Jordan using satellite and environmental data sources.

## Project Idea

The project processes geospatial datasets such as vegetation indices, evapotranspiration indicators, and water-related measurements to build tile-level agricultural features and predictions.

## Key Features

- Grid-based geospatial processing for Jordan
- Satellite data feature extraction
- Agricultural patch feature generation
- Machine learning pipeline for patch-level prediction
- Export-ready prediction outputs

## Tech Stack

- Python
- Jupyter Notebook
- Pandas
- GeoPandas
- Raster and geospatial data processing
- Scikit-learn / Joblib

## Repository Contents

- `00_run_pipeline.ipynb`: main pipeline notebook
- `jordan_agritiles/`: Python package containing the project logic
- `data/grid/`: Jordan grid definition used by the pipeline

## Data Notes

Large raw datasets, derived datasets, trained models, and generated exports are not included in this repository.

Ignored folders include:

- `data/raw/`
- `data/derived/`
- `models/`
- `exports/`

## Status

This project is prepared as a clean portfolio version for GitHub.
