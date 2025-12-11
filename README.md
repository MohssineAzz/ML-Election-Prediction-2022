# French Presidential Election Prediction 2022

## Overview

This project aims to predict the results of the 2022 French Presidential Election (specifically the second tour score for Emmanuel Macron) using socio-demographic data from various sources (INSEE, etc.).

## Data Sources

The project merges several datasets:
- **Election Results**: Results from the second tour of the 2022 election.
- **Socio-demographic Data**:
  - Standard of living (Niveau de vie)
  - Population by age
  - INSEE characteristics (communes-france)

## Methodology

The project involves a machine learning pipeline:
1.  **Data Cleaning & Merging**: Aggregating data from multiple Excel/CSV files, cleaning missing values, and handling categorical variables.
2.  **Feature Engineering**: Selecting relevant features for the model.
3.  **Modeling**: Training models (e.g., XGBoost, Gradient Boosting) to predict the vote share.

## Files

- `ml_projet.ipynb` / `ml_projet_final.ipynb`: Main notebooks containing the analysis and model training.
- `ml_projet.py`: Python script version of the project.
- `dataset/`: Contains the raw data files (ignored in git).

## Usage

To run the analysis, open `ml_projet_final.ipynb` in a Jupyter Notebook environment. Ensure the dataset files are placed in the `dataset/` directory.

## Authors

- **Mohssine Azzizi/Oussama Hakik**



