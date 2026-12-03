# CourseraIBM-Course-10-Project-Capstone-
A repository dedicated to the completion of Course 10 (Coursera Data Science Professional Certificate)

## Predicting Falcon 9 first-stage landings

IBM Applied Data Science Capstone · Christian Schubert

Can launch characteristics help predict whether a Falcon 9 first stage will land successfully? This project explores historical launches using Python, SQL, interactive maps and a dashboard, then compares four classifiers on the landing outcome. Booster recovery matters because it can enable reuse. The analysis does not estimate launch costs.

[View the capstone presentation]([https://github.com/CWSchub/CourseraIBM-Course-10-Project-Capstone-/commit/ad509ad34e5ead549a351e3a94789e191c063c73#diff-911c37d14ad0c64eb33335d6a6ea795f2e84fe05f063b980ff61f0bf9c881cd0](https://github.com/CWSchub/CourseraIBM-Course-10-Project-Capstone-/blob/ad509ad34e5ead549a351e3a94789e191c063c73/Data%20Science%20Capstone%20Project%20Report.pdf))

## Findings

- **Landing outcomes varied by orbit.** In the 90-launch analysis, 12 of 14 very low Earth orbit (VLEO) launches recorded a successful landing, compared with 14 of 27 geostationary transfer orbit (GTO) launches.
- **KSC LC-39A led the dashboard sample.** It accounted for 10 of the 24 successful landings across all sites. Within KSC LC-39A, 10 of 13 launches recorded a successful landing (76.9%).
- **The decision tree led the saved model comparison.** On the 18-launch test set, it correctly identified 11 of 12 recorded successes and 5 of 6 launches with no recorded success. It made one false-positive and one false-negative prediction.

| Classifier | Best mean accuracy in 10-fold cross-validation | Test accuracy |
|---|---:|---:|
| Logistic regression | 84.64% | 15/18 (83.3%) |
| Support vector machine | 84.82% | 15/18 (83.3%) |
| Decision tree | 89.11% | 16/18 (88.9%) |
| K-nearest neighbours | 84.82% | 15/18 (83.3%) |

Cross-validation compared hyperparameter settings on the training data. The test column reports predictions for a single 18-launch split. One prediction changes test accuracy by 5.6 percentage points. The course workflow fitted the feature scaler before the split, so validation and test observations influenced preprocessing. A stronger evaluation would split first and fit the scaler inside each cross-validation fold.

## Explore the repository

| Stage | Files | What to look for |
|---|---|---|
| Collect launch records | [SpaceX API notebook](M1_spacex-data-collection-api-v2.ipynb) · [Execution notes](M1_spacex-data-collection-api-v2-execution-notes.md) | Live API requests, IBM’s archived JSON response and a cell-by-cell account of the failed enrichment. |
| Scrape launch tables | [Wikipedia notebook](M1_jupyter-labs-webscraping.ipynb) | Extraction of launch records from a fixed revision of the Falcon 9 and Falcon Heavy launch history. |
| Prepare the target | [Data wrangling notebook](M1_labs-jupyter-spacex-Data%20wrangling.ipynb) | Landing outcome categories, missing values and the binary classification target. |
| Explore launch patterns | [Visual EDA](M2_edadataviz.ipynb) · [SQL analysis](M2_jupyter-labs-eda-sql-coursera_sqllite.ipynb) · [SQLite database](my_data1.db) | Landing rates by orbit and year, payload comparisons, launch sites and mission outcomes. |
| Explore launch sites | [Folium notebook](M3_lab_jupyter_launch_site_location.ipynb) | Site locations, clustered outcome markers and distances to selected reference points. |
| Filter dashboard results | [Dash app](spacex-dash-app.py) · [Dashboard CSV](spacex_launch_dash.csv) | Site-level landing outcomes and payload-range comparisons by booster version. |
| Compare classifiers | [Modelling notebook](M4_SpaceX_Machine%20Learning%20Prediction_Part_5.ipynb) | Grid searches, cross-validation scores and test-set confusion matrices. |

## Data and interpretation

The course labs use different datasets. The landing analysis and modelling use **90 launches**, the SQL mission-outcome query covers **101 records**, and the map and dashboard use **56 launches**. Percentages should be interpreted within the corresponding sample.

The modelling target is **first-stage landing success**. Class 1 includes recorded successful landings, including ocean landings. Class 0 combines unsuccessful and unknown outcomes. A mission can deliver its payload successfully even when its first stage has no recorded successful landing.

The API notebook preserves the original execution evidence. The live launch request returned HTTP 522, while IBM’s JSON snapshot returned HTTP 200. Later live detail requests failed during JSON decoding, which prevented construction and export of the enriched table. The wrangling lab starts from IBM’s supplied CSV. See the [execution notes](M1_spacex-data-collection-api-v2-execution-notes.md) for the affected cells.

## Run the dashboard locally

From the repository root, with a Python environment active:

```bash
python -m pip install dash pandas plotly
python spacex-dash-app.py
```

Open [the local dashboard](http://127.0.0.1:8050). Select **All Sites** to see how successful landings are distributed across sites, or choose one site to see its success/failure split. The payload slider filters the scatter plot. If the charts start blank, explicitly select **All Sites** in the dropdown.

The script downloads its input on startup and rewrites the local `spacex_launch_dash.csv`, so running it as supplied requires internet access even when the CSV is already present.

## Run the notebooks

Open the notebooks in Jupyter and follow the repository table in module order. Most labs load their own course datasets over the network. The main Python packages are pandas, NumPy, Requests, Beautiful Soup, Matplotlib, Seaborn, Folium and scikit-learn. The SQL notebook uses SQLite and IPython SQL magics and includes its own package setup cells. Use an isolated environment for those lab-specific dependencies.

Some notebooks retain IBM Skills Network setup cells that import `piplite`. In a standard local Jupyter kernel, install the listed packages in that kernel’s environment and skip the `piplite` cell. Saved outputs document the reported run; availability of the external sources can affect a fresh run.

## Credits

The lab notebooks, presentation template and prepared course datasets originate from the IBM Data Science Professional Certificate’s Applied Data Science Capstone. Launch information comes from the SpaceX API dataset and Wikipedia launch tables. Original lab credits are retained in the notebooks.

