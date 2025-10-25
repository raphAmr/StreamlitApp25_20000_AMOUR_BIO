import streamlit as st
import pandas as pd
import requests
import io

# --- Data URLs ---
MUT_DATA_URL = "https://www.data.gouv.fr/api/1/datasets/r/4d3e5a8b-9649-4c41-86ec-5420eb6b530c"

# --- Load dataset ---
@st.cache_data(show_spinner="Fetching data (CSV)...", ttl="1d")
def load_mutation_data() -> pd.DataFrame:
    try:
        response = requests.get(MUT_DATA_URL)
        response.raise_for_status()
        file_bytes = io.BytesIO(response.content)
        df = pd.read_csv(file_bytes, sep=';', encoding='utf-8')

    except Exception as e:
        print(f"AN ERROR OCCURRED loading data: {e}")
        st.error(f"Error loading CSV data: {e}")
        return pd.DataFrame()

    if df.empty:
        st.error("data file (CSV) is empty.")
        return pd.DataFrame()

    return df
