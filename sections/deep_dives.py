import streamlit as st
import plotly.graph_objects as go
import pandas as pd

def render(df, tables):
    st.title("In-Depth Analysis")
    
    st.markdown("""
    This section provides detailed analysis of variant propagation 
    at the departmental level, allowing identification of geographic patterns 
    and specific trajectories.
    """)
    
    # Data preparation
    df_clean = df.copy()
    df_clean['date'] = pd.to_datetime(df_clean['semaine'].str.split('-').str[0:3].str.join('-'))
    df_clean = df_clean.rename(columns={
        'dep': 'departement',
        'tx_A1': 'variant_A',
        'tx_B1': 'variant_B',
        'tx_C1': 'variant_C'
    })
    
# ========== DEPARTMENT COMPARISON ==========
    st.markdown("---")
    st.subheader("Temporal Comparison Between Departments")
    
    st.markdown("""
    Select up to 5 departments to compare their temporal evolution.
    """)
    
    # Department selection
    departements_disponibles = sorted(df_clean['departement'].unique())
    
    # Default departments
    deps_default = ['75', '13', '69', '59', '33'] if all(d in departements_disponibles for d in ['75', '13', '69', '59', '33']) else departements_disponibles[:5]
    
    deps_selected = st.multiselect(
        "Select departments to compare (max 5)",
        options=departements_disponibles,
        default=deps_default,
        max_selections=5
    )
    
    if len(deps_selected) == 0:
        st.warning("Please select at least one department to display the chart.")
    else:
        # Filter data
        df_filtered = df_clean[df_clean['departement'].isin(deps_selected)].copy()
        
        # Time slider
        dates_disponibles = sorted(df_clean['date'].unique())
        date_selected = st.select_slider(
            "Reference date",
            options=dates_disponibles,
            value=dates_disponibles[len(dates_disponibles)//2],
            format_func=lambda x: x.strftime('%m/%d/%Y')
        )
        
        # Create chart
        fig = go.Figure()
        
        # Colors for departments
        colors = ['#3498db', '#e74c3c', '#2ecc71', '#f39c12', '#9b59b6']
        
        for i, dep in enumerate(deps_selected):
            df_dep = df_filtered[df_filtered['departement'] == dep].sort_values('date')
            
            fig.add_trace(go.Scatter(
                x=df_dep['date'],
                y=df_dep['variant_C'],
                name=f'Dept. {dep}',
                line=dict(color=colors[i % len(colors)], width=2),
                mode='lines'
            ))
        
        # Add vertical line for selected date
        fig.add_vline(
            x=date_selected.timestamp() * 1000,
            line_dash="dash",
            line_color="red",
            opacity=0.5,
            annotation_text=f"Selected date",
            annotation_position="top"
        )
        
        fig.update_layout(
            title="Evolution of Variant C by Department",
            xaxis_title="Date",
            yaxis_title="Variant C Rate (%)",
            hovermode='x unified',
            height=500,
            template='plotly_white'
        )
        
        st.plotly_chart(fig, width='stretch')
    
# ========== FOCUS ON 1 DEPARTMENT ==========
    st.markdown("---")
    st.subheader("Focus: Detailed Evolution of One Department")
    
    st.markdown("""
    Select a department to visualize the detailed evolution of the three variants.
    """)
    
    dep_focus = st.selectbox(
        "Department to analyze",
        options=sorted(df_clean['departement'].unique()),
        index=sorted(df_clean['departement'].unique()).index('75') if '75' in df_clean['departement'].unique() else 0
    )
    
    df_dep_focus = df_clean[df_clean['departement'] == dep_focus].sort_values('date')
    
    if not df_dep_focus.empty:
        fig_focus = go.Figure()
        
        fig_focus.add_trace(go.Scatter(
            x=df_dep_focus['date'],
            y=df_dep_focus['variant_A'],
            name='Variant A (Alpha)',
            line=dict(color='#3498db', width=2),
            fill='tozeroy'
        ))
        
        fig_focus.add_trace(go.Scatter(
            x=df_dep_focus['date'],
            y=df_dep_focus['variant_B'],
            name='Variant B (Beta)',
            line=dict(color='#e74c3c', width=2),
            fill='tozeroy'
        ))
        
        fig_focus.add_trace(go.Scatter(
            x=df_dep_focus['date'],
            y=df_dep_focus['variant_C'],
            name='Variant C (Delta)',
            line=dict(color='#2ecc71', width=2),
            fill='tozeroy'
        ))
        
        fig_focus.update_layout(
            title=f"Variant Evolution - Department {dep_focus}",
            xaxis_title="Date",
            yaxis_title="Rate (%)",
            hovermode='x unified',
            height=500,
            template='plotly_white'
        )
        
        st.plotly_chart(fig_focus, width='stretch')
        
        # Department statistics
        col_stat1, col_stat2, col_stat3 = st.columns(3)
        
        with col_stat1:
            moy_c = df_dep_focus['variant_C'].mean()
            st.metric(f"Variant C (average)", f"{moy_c:.1f}%")
        
        with col_stat2:
            moy_a = df_dep_focus['variant_A'].mean()
            st.metric(f"Variant A (average)", f"{moy_a:.1f}%")
        
        with col_stat3:
            moy_b = df_dep_focus['variant_B'].mean()
            st.metric(f"Variant B (average)", f"{moy_b:.1f}%")
        
        # Transition date
        transition = df_dep_focus[df_dep_focus['variant_C'] > 50]['date'].min()
        if pd.notna(transition):
            st.info(f"**Transition date**: Variant C became majority (>50%) on {transition.strftime('%m/%d/%Y')}")
        else:
            st.warning("Variant C never exceeded 50% in this department during the study period")

# ========== DEPARTMENTS × TIME HEATMAP ==========
    st.markdown("---")
    st.subheader("Heatmap: Spatial Propagation of Variants")
    
    st.markdown("""
    This heatmap visualizes the wave of variant propagation across 
    French departments over time.
    """)
    
    # Variant selection
    col_select1, col_select2, col_select3 = st.columns([2, 2, 2])
    
    with col_select1:
        variant_choice = st.selectbox(
            "Variant to analyze",
            ["Variant C", "Variant A", "Variant B"],
            index=0,
            help="Choose which variant to visualize in the heatmap"
        )
    
    # Map choice to corresponding column
    variant_mapping = {
        "Variant C": ("variant_C", "Greens"),
        "Variant A": ("variant_A", "Blues"),
        "Variant B": ("variant_B", "Reds")
    }
    
    variant_col, variant_colorscale = variant_mapping[variant_choice]
    
    # Color palettes by variant
    color_scales = {
        "Greens": [
            [0, '#f8f9fa'],
            [0.3, '#e8f5e9'],
            [0.5, '#a5d6a7'],
            [0.7, '#66bb6a'],
            [0.85, '#43a047'],
            [1, '#2e7d32']
        ],
        "Blues": [
            [0, '#f8f9fa'],
            [0.3, '#e3f2fd'],
            [0.5, '#90caf9'],
            [0.7, '#42a5f5'],
            [0.85, '#1e88e5'],
            [1, '#1565c0']
        ],
        "Reds": [
            [0, '#f8f9fa'],
            [0.3, '#ffebee'],
            [0.5, '#ef9a9a'],
            [0.7, '#e57373'],
            [0.85, '#e53935'],
            [1, '#c62828']
        ]
    }
    
    # Prepare data for heatmap
    heatmap_data = df_clean.pivot_table(
        index='departement',
        columns='date',
        values=variant_col,
        aggfunc='mean'
    )
    
    # Remove departments with too many missing values
    completeness = heatmap_data.notna().sum(axis=1) / len(heatmap_data.columns)
    heatmap_data = heatmap_data[completeness > 0.8]
    
    # Calculate date when each department reaches 50%
    date_dominance = {}
    for dep in heatmap_data.index:
        dep_series = heatmap_data.loc[dep]
        first_date_50 = dep_series[dep_series > 50].index.min() if (dep_series > 50).any() else pd.NaT
        if pd.notna(first_date_50):
            date_dominance[dep] = first_date_50
    
    # Sort by dominance date
    sorted_deps = sorted(date_dominance.items(), key=lambda x: x[1])
    
    if sorted_deps:
        sorted_dep_list = [dep for dep, _ in sorted_deps]
        remaining_deps = [d for d in heatmap_data.index if d not in sorted_dep_list]
        sorted_dep_list.extend(remaining_deps)
        heatmap_data = heatmap_data.loc[sorted_dep_list]
    
    # Fill NaN with 0
    heatmap_data = heatmap_data.fillna(0)
    
    # Visualization options
    with col_select2:
        nb_deps_afficher = st.slider(
            "Number of departments",
            min_value=15,
            max_value=min(60, len(heatmap_data)),
            value=30,
            step=5,
            help="30 recommended for readability"
        )
    
    with col_select3:
        frequence_dates = st.selectbox(
            "Date frequency",
            ["All", "1/2", "1/3"],
            index=1
        )
    
    # Limit number of departments
    heatmap_display = heatmap_data.head(nb_deps_afficher)
    
    # Subsample dates
    if frequence_dates == "1/2":
        cols_to_show = heatmap_display.columns[::2]
    elif frequence_dates == "1/3":
        cols_to_show = heatmap_display.columns[::3]
    else:
        cols_to_show = heatmap_display.columns
    
    heatmap_display = heatmap_display[cols_to_show]
    
    # Create heatmap
    fig_heat = go.Figure(data=go.Heatmap(
        z=heatmap_display.values,
        x=[d.strftime('%m/%d') for d in heatmap_display.columns],
        y=heatmap_display.index,
        colorscale=color_scales[variant_colorscale],
        colorbar=dict(
            title=dict(
                text=f"{variant_choice}<br>(%)",
                side="right"
            ),
            tickmode="linear",
            tick0=0,
            dtick=25,
            len=0.7
        ),
        hovertemplate=f'<b>Dept. %{{y}}</b><br>%{{x}}/2021<br><b>{variant_choice}: %{{z:.1f}}%</b><extra></extra>',
        zmin=0,
        zmax=100
    ))
    
    fig_heat.update_layout(
        title=f"Heatmap: Propagation of {variant_choice} (Top {nb_deps_afficher})",
        xaxis_title="",
        yaxis_title="Department (sorted by arrival order)",
        height=max(500, nb_deps_afficher * 12),
        xaxis=dict(
            tickangle=0,
            tickfont=dict(size=10),
            side='bottom'
        ),
        yaxis=dict(
            tickfont=dict(size=10),
            autorange='reversed'
        ),
        template='plotly_white',
        margin=dict(l=50, r=120, t=80, b=50)
    )
    
    # Add vertical line for July 2021
    juillet_dates = [d for d in heatmap_display.columns if d.month == 7 and d.year == 2021]
    if juillet_dates:
        fig_heat.add_vline(
            x=list(heatmap_display.columns).index(juillet_dates[0]),
            line_dash="dash",
            line_color="red",
            opacity=0.5,
            annotation_text="July",
            annotation_position="top"
        )
    
    st.plotly_chart(fig_heat, width='stretch')
    
    # Contextual analysis according to variant
    st.markdown("### Interpretation")
    
    if variant_choice == "Variant C":
        if sorted_deps:
            col_obs1, col_obs2, col_obs3 = st.columns(3)
            
            with col_obs1:
                premier_dep = sorted_deps[0][0]
                premier_date = sorted_deps[0][1].strftime('%m/%d/%Y')
                st.info(f"""
                **First**  
                Dept. **{premier_dep}**  
                {premier_date}
                """)
            
            with col_obs2:
                if len(sorted_deps) > 1:
                    median_idx = len(sorted_deps)//2
                    median_dep = sorted_deps[median_idx][0]
                    median_date = sorted_deps[median_idx][1].strftime('%m/%d/%Y')
                    st.metric(
                        "Median",
                        median_date,
                        delta=f"Dept. {median_dep}"
                    )
            
            with col_obs3:
                dernier_dep = sorted_deps[-1][0]
                dernier_date = sorted_deps[-1][1].strftime('%m/%d/%Y')
                ecart_jours = (sorted_deps[-1][1] - sorted_deps[0][1]).days
                st.warning(f"""
                **Last**  
                Dept. **{dernier_dep}**  
                +{ecart_jours} days
                """)
        
        st.success("""
        **Observed Pattern (Variant C)**: 
        - **Progressive gradient**: transition white → dark green in 2-4 weeks
        - **Strong synchronization**: most departments switch almost simultaneously
        - **Final homogeneity**: all converge toward 90-100%
        - **Rapid dominance**: established as early as July 2021
        """)
    
    elif variant_choice == "Variant A":
        st.info("""
        **Observed Pattern (Variant A)**: 
        - **Progressive decline**: dominant at the beginning of the period (blue), then disappears (white)
        - **Inverse transition**: from blue to white (≠ Variant C)
        - **Rapid extinction**: nearly absent as of July 2021
        - **Supplanted by C**: negative selective advantage
        """)
    
    elif variant_choice == "Variant B":
        st.warning("""
        **Observed Pattern (Variant B)**: 
        - **Always minority**: never > 10% in most departments
        - **Very light heatmap**: little red (low prevalence)
        - **No dominance**: no department switches mainly to B
        - **Rapidly erased**: disappears as of June-July 2021
        """)