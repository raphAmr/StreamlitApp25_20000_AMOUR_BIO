import streamlit as st
import pandas as pd
from utils.io import load_mutation_data
from utils.prep import make_tables
from sections import intro, overview, deep_dives, conclusions, map

st.set_page_config(
    page_title="COVID-19 Variants Dashboard",
    page_icon="",
    layout="wide"
)

@st.cache_data(show_spinner="Chargement des données...")
def get_data():
    df_raw = load_mutation_data()
    tables = make_tables(df_raw)
    return df_raw, tables

# Chargement des données
raw, tables = get_data()

# ========== SIDEBAR - NAVIGATION ==========
st.sidebar.title("Navigation")
page = st.sidebar.radio(
    "Sections",
    ["Introduction", 
     "National Evolution", 
     "France Map",
     "Depth Analysis",
     "Conclusions"],
    index=0
)

# Informations sidebar
st.sidebar.markdown("---")
st.sidebar.info(f"""
**{len(raw):,}** lignes  
**{raw['dep'].nunique()}** départements  
**{tables['timeseries']['date'].min().strftime('%m/%Y')}** → **{tables['timeseries']['date'].max().strftime('%m/%Y')}**
""")

st.sidebar.markdown("---")
st.sidebar.caption("Source: https://www.data.gouv.fr/datasets/old-donnees-de-laboratoires-pour-le-depistage-indicateurs-sur-les-mutations/")
st.sidebar.caption("Licence: Etalab-2.0")

# ========== ROUTING VERS LES SECTIONS ==========
if page == "Introduction":
    intro.render(raw, tables)
elif page == "National Evolution":
    overview.render(raw, tables)
elif page == "France Map":
    map.render(raw, tables)
elif page == "Depth Analysis":
    deep_dives.render(raw, tables)
elif page == "Conclusions":
    conclusions.render(raw, tables)