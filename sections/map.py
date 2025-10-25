import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
import pandas as pd
import json
from pathlib import Path

def render(df, tables):
    st.title("France Map: Geographic Spread of Variants")
    
# ========== DATA PREPARATION ==========
    df_clean = df.copy()
    df_clean['date'] = pd.to_datetime(df_clean['semaine'].str.split('-').str[0:3].str.join('-'))
    df_clean = df_clean.rename(columns={
        'dep': 'departement',
        'tx_A1': 'variant_A',
        'tx_B1': 'variant_B',
        'tx_C1': 'variant_C'
    })
    
    # Normalize department codes (add 0 in front if necessary)
    df_clean['departement'] = df_clean['departement'].astype(str).str.zfill(2)
    
# ========== GEOJSON LOADING ==========
    geojson_path = Path("assets/departements.geojson")
    
    if not geojson_path.exists():
        st.error("""
        **GeoJSON file not found**
        
        Please download the file and place it in `assets/departements.geojson`
        
        PowerShell command:
```
        mkdir assets
        Invoke-WebRequest -Uri "https://raw.githubusercontent.com/gregoiredavid/france-geojson/master/departements-version-simplifiee.geojson" -OutFile "assets\\departements.geojson"
```
        """)
        st.stop()
    
    # Load GeoJSON
    with open(geojson_path, 'r', encoding='utf-8') as f:
        geojson = json.load(f)
    
# ========== CONTROLS ==========
    st.markdown("### Controls")
    
    col1, col2 = st.columns([1, 2])
    
    with col1:
        variant_choice = st.selectbox(
            "Variant to visualize",
            ["Variant C", "Variant A", "Variant B"],
            index=0,
            key="variant_select"
        )
    
    variant_mapping = {
        "Variant C": ("variant_C", "Greens", "C"),
        "Variant A": ("variant_A", "Blues", "A"),
        "Variant B": ("variant_B", "Reds", "B")
    }
    variant_col, color_scale, icon = variant_mapping[variant_choice]
    
    # Time slider
    dates_disponibles = sorted(df_clean['date'].unique())
    
    with col2:
        # Get index from session_state or use middle by default
        if 'date_index' in st.session_state:
            default_idx = st.session_state.date_index
        else:
            default_idx = len(dates_disponibles) // 2
        
        # Ensure index is valid
        default_idx = max(0, min(default_idx, len(dates_disponibles) - 1))
        
        date_selectionnee = st.select_slider(
            "Date",
            options=dates_disponibles,
            value=dates_disponibles[default_idx],
            format_func=lambda x: x.strftime('%B %d, %Y'),
            key="date_slider"
        )
        
        # Update index in session_state when slider changes
        st.session_state.date_index = dates_disponibles.index(date_selectionnee)
    
    # Filter data for the date
    df_date = df_clean[df_clean['date'] == date_selectionnee].copy()
    
# ========== STATISTICS ==========
    st.markdown("---")
    
    col_stat1, col_stat2, col_stat3, col_stat4 = st.columns(4)
    
    moy = df_date[variant_col].mean()
    max_val = df_date[variant_col].max()
    max_dep = df_date.loc[df_date[variant_col].idxmax(), 'departement']
    min_val = df_date[variant_col].min()
    min_dep = df_date.loc[df_date[variant_col].idxmin(), 'departement']
    ecart = df_date[variant_col].std()
    
    with col_stat1:
        st.metric(f"{icon} - National Average", f"{moy:.1f}%")
    
    with col_stat2:
        st.metric("Maximum", f"{max_val:.1f}%", delta=f"Dept. {max_dep}")
    
    with col_stat3:
        st.metric("Minimum", f"{min_val:.1f}%", delta=f"Dept. {min_dep}")
    
    with col_stat4:
        st.metric("Dispersion", f"{ecart:.1f}%", help="Standard deviation between departments")
    
# ========== CHOROPLETH MAP ==========
    st.markdown("---")
    
    # Create map
    fig = px.choropleth_mapbox(
        df_date,
        geojson=geojson,
        locations='departement',
        featureidkey='properties.code',
        color=variant_col,
        color_continuous_scale=color_scale,
        range_color=[0, 100],
        mapbox_style='carto-positron',
        zoom=4.8,
        center={'lat': 46.7, 'lon': 2.5},
        opacity=0.7,
        labels={variant_col: f'{variant_choice} (%)'},
        hover_name='departement',
        hover_data={
            'departement': False,
            variant_col: ':.1f',
            'variant_A': ':.1f',
            'variant_B': ':.1f',
            'variant_C': ':.1f'
        }
    )
    
    fig.update_layout(
        height=700,
        margin=dict(l=0, r=0, t=40, b=0),
        title={
            'text': f"{icon} - {variant_choice} - {date_selectionnee.strftime('%B %d, %Y')}",
            'x': 0.5,
            'xanchor': 'center',
            'font': {'size': 20}
        },
        coloraxis_colorbar=dict(
            title=f"{variant_choice}<br>(%)",
            thicknessmode="pixels",
            thickness=15,
            lenmode="pixels",
            len=300,
            yanchor="middle",
            y=0.5,
            tickmode='linear',
            tick0=0,
            dtick=25
        )
    )
    
    # Customize hover
    fig.update_traces(
        hovertemplate='<b>Department %{hovertext}</b><br>' +
                      f'<b>{variant_choice}: %{{z:.1f}}%</b><br>' +
                      'Variant A: %{customdata[0]:.1f}%<br>' +
                      'Variant B: %{customdata[1]:.1f}%<br>' +
                      'Variant C: %{customdata[2]:.1f}%<extra></extra>'
    )
    
    st.plotly_chart(fig, width='stretch')
    
# ========== INTERPRETIVE LEGEND ==========
    st.markdown("---")
    
    col_leg1, col_leg2 = st.columns(2)
    
    with col_leg1:
        st.markdown("### Color Scale")
        
        if variant_choice == "Variant C":
            st.success("""
            **Scale interpretation (Variant C)**
            
            - Light green: Emergence (< 50%)
            - Medium green: Growth (50-75%)
            - Dark green: Dominant (> 75%)
            
            Variant C (Delta) rapidly reaches high levels in all 
            departments, illustrating its transmissibility advantage.
            """)
        elif variant_choice == "Variant A":
            st.info("""
            **Scale interpretation (Variant A)**
            
            - Light blue: Decline (< 25%)
            - Medium blue: Present (25-50%)
            - Dark blue: Dominant (> 50%)
            
            Variant A (Alpha) is majority at the beginning of the period then rapidly declines 
            against the Delta variant.
            """)
        else:
            st.error("""
            **Scale interpretation (Variant B)**
            
            - Light red: Minority (< 10%)
            - Medium red: Present (10-20%)
            - Dark red: Significant (> 20%)
            
            Variant B (Beta) remains minority throughout the period, 
            never achieving dominance in any department.
            """)
    
    with col_leg2:
        st.markdown("### Contextual Analysis")
        
        # Contextual message according to variant and date
        if variant_choice == "Variant C":
            if moy > 90:
                st.success(f"""
                **Total dominance**
                
                Variant C is present at more than 90% on average at this date.
                The transition is complete across French territory.
                Almost all new cases are attributable to the Delta variant.
                """)
            elif moy > 50:
                st.info(f"""
                **Transition in progress**
                
                Variant C becomes majority at this date ({moy:.1f}% on average).
                Some departments are still in transition phase.
                Variants A and B are rapidly declining.
                """)
            else:
                st.warning(f"""
                **Emergence phase**
                
                Variant C is progressing but remains minority ({moy:.1f}% on average).
                Variants A and B are still significantly present.
                Competition between variants is ongoing.
                """)
        
        elif variant_choice == "Variant A":
            if moy < 10:
                st.success(f"""
                **Near-total extinction**
                
                Variant A has almost disappeared ({moy:.1f}% on average),
                supplanted by variant C whose transmissibility is superior.
                """)
            elif moy < 30:
                st.info(f"""
                **Advanced decline**
                
                Variant A is rapidly regressing against variant C.
                Its average presence of {moy:.1f}% testifies to a transition phase.
                """)
            else:
                st.warning(f"""
                **Still dominant**
                
                Variant A remains significant at this date ({moy:.1f}% on average).
                Variant C has not yet established its dominance.
                """)
        
        else:  # Variant B
            if moy < 5:
                st.info(f"""
                **Minority**
                
                Variant B has never been dominant in France.
                It represents less than 5% of cases on average ({moy:.1f}%).
                Its low transmissibility prevents it from competing with other variants.
                """)
            else:
                st.warning(f"""
                **Locally present**
                
                Variant B is detected in some departments ({moy:.1f}% on average).
                However, it remains minority at the national level.
                """)
    
# ========== TIME NAVIGATION ==========
    st.markdown("---")
    st.markdown("### Quick Navigation")
    
    col_nav1, col_nav2, col_nav3, col_nav4 = st.columns(4)
    
    current_idx = dates_disponibles.index(date_selectionnee)
    
    # Initialize index in session_state if necessary
    if 'date_index' not in st.session_state:
        st.session_state.date_index = current_idx
    
    with col_nav1:
        if st.button("First week", use_container_width=True):
            st.session_state.date_index = 0
            st.rerun()
    
    with col_nav2:
        # Go back 7 days (or as much as possible)
        if st.button("Go back 7 days", use_container_width=True, disabled=(current_idx == 0)):
            # Find date 7 days before
            date_cible = date_selectionnee - pd.Timedelta(days=7)
            # Find closest date index (manual method)
            nouvelle_idx = 0
            for i, date in enumerate(dates_disponibles):
                if date <= date_cible:
                    nouvelle_idx = i
                else:
                    break
            st.session_state.date_index = max(0, nouvelle_idx)
            st.rerun()
    
    with col_nav3:
        # Go forward 7 days (or as much as possible)
        if st.button("Go forward 7 days", use_container_width=True, disabled=(current_idx == len(dates_disponibles) - 1)):
            # Find date 7 days after
            date_cible = date_selectionnee + pd.Timedelta(days=7)
            # Find closest date index (manual method)
            nouvelle_idx = len(dates_disponibles) - 1
            for i, date in enumerate(dates_disponibles):
                if date >= date_cible:
                    nouvelle_idx = i
                    break
            st.session_state.date_index = min(len(dates_disponibles) - 1, nouvelle_idx)
            st.rerun()
    
    with col_nav4:
        if st.button("Last week", use_container_width=True):
            st.session_state.date_index = len(dates_disponibles) - 1
            st.rerun()