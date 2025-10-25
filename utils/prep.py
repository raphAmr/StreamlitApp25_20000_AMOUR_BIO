import pandas as pd

def make_tables(df_raw):
    """Prépare les tables agrégées"""
    
    # Nettoyage et renommage
    df = df_raw.copy()
    
    # Extraction de la date de début depuis 'semaine' (format: "2021-05-31-2021-06-06")
    df['date'] = pd.to_datetime(df['semaine'].str.split('-').str[0:3].str.join('-'))
    
    # Renommage pour clarté
    df = df.rename(columns={
        'dep': 'departement',
        'tx_A1': 'variant_A',
        'tx_B1': 'variant_B', 
        'tx_C1': 'variant_C',
        'tx_crib': 'taux_criblage',
        'nb_pos': 'total_cas'
    })
    
    # Table 1 : Évolution nationale (moyenne des taux par semaine)
    timeseries = df.groupby('date').agg({
        'variant_A': 'mean',
        'variant_B': 'mean',
        'variant_C': 'mean',
        'total_cas': 'sum'
    }).reset_index().sort_values('date')
    
    # Table 2 : Par département (dernière semaine disponible)
    last_date = df['date'].max()
    by_region = df[df['date'] == last_date].groupby('departement').agg({
        'variant_A': 'mean',
        'variant_B': 'mean',
        'variant_C': 'mean',
        'taux_criblage': 'mean',
        'total_cas': 'sum'
    }).reset_index()
    
    # Table 3 : Données géographiques (pour la carte - dernière semaine)
    geo = by_region.copy()
    
    tables = {
        "timeseries": timeseries,
        "by_region": by_region,
        "geo": geo
    }
    
    return tables