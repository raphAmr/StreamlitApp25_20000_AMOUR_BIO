# Dashboard COVID-19 : Évolution des Variants en France

## Description
This project visualizes the rapid transition from Alpha (Variant A) and Beta (Variant B) to Delta (Variant C) dominance in France during summer 2021. The dashboard provides:

- **National evolution** tracking with key milestone dates
- **Interactive France map** with temporal slider and variant selection
- **Departmental heatmap** showing propagation patterns
- **Comparative analysis** between departments
- **Public health insights** on variant replacement dynamics
## How to Run Locally

1.  **Create and activate a virtual environment (Recommended):**
Open a terminal window inside this project folder, then run :
    ```bash
    python -m venv .venv
    # On Windows
    .venv\Scripts\activate
    # On macOS/Linux
    source .venv/bin/activate
    ```
2.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```
3.  **Run the Streamlit app:**
    ```bash
    streamlit run app.py
    ```
    The application should open automatically in your web browser.

## Source de Données
- **Source**: https://www.data.gouv.fr/datasets/old-donnees-de-laboratoires-pour-le-depistage-indicateurs-sur-les-mutations/
- **Licence**: open licence
- **Downlaod URL**: https://www.data.gouv.fr/api/1/datasets/r/4d3e5a8b-9649-4c41-86ec-5420eb6b530c

## Structure
- `app.py`: Main application file
* `utils/`: Contains helper modules:
    * `io.py`: Functions for downloading and caching raw data from URLs.
    * `prep.py`: Functions for cleaning, merging, calculating metrics (% change, baselines), and preparing aggregated tables for visualization.
    * `viz.py`: Functions responsible for generating the Plotly charts.
* `sections/`: Contains modules for each page (view) of the application:
    * `intro.py`: Renders the introduction and methodology page.
    * `overview.py`: Renders global data analysis 
    * `maps.py` : Renders a France Map to show evolution by department 
    * `deep_dives.py`: Renders detailled graphe to show evolution by department
    * `conclusions.py`: Renders the conclusions.
* `assets/`:    
    * `departements.geojson`
## Auteur
Raphael Amour - EFREI 2025