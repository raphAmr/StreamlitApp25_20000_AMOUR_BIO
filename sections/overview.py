import streamlit as st
from utils.viz import line_chart

def render(df, tables):
    st.title("National Evolution: The Dominance of Variant C")
    
    # Calculate metrics
    taux_c_moyen = tables['timeseries']['variant_C'].mean()
    taux_a_moyen = tables['timeseries']['variant_A'].mean()
    taux_b_moyen = tables['timeseries']['variant_B'].mean()
    
    total_cas = tables['timeseries']['total_cas'].sum()
    
    # Calculate duration in days
    date_debut = tables['timeseries']['date'].min()
    date_fin = tables['timeseries']['date'].max()
    duree_jours = (date_fin - date_debut).days
    
# ========== KPIs ==========
    st.subheader("Key Indicators")
    
    col1, col2, col3, col4, col5 = st.columns(5)
    
    with col1:
        st.metric(
            "Variant A (average)",
            f"{taux_a_moyen:.1f}%"
        )
    
    with col2:
        st.metric(
            "Variant B (average)",
            f"{taux_b_moyen:.1f}%"
        )
    
    with col3:
        st.metric(
            "Variant C (average)",
            f"{taux_c_moyen:.1f}%"
        )

    with col4:
        st.metric(
            "Total Positive Cases",
            f"{total_cas:,.0f}".replace(",", " ")
        )
    
    with col5:
        st.metric(
            "Analysis Duration",
            f"{duree_jours} days"
        )
    
# ========== MAIN CHART ==========
    st.markdown("---")
    st.subheader("Temporal Evolution of Variants")
    
    # Call chart function
    line_chart(tables["timeseries"])

    st.info("""
    This chart shows the evolution of the three variants at the national level from June 2021 to late December 2021. 
    We can observe a rapid transition from variant A (Alpha) to variant C (Delta) within a few weeks.
    """)
    
# ========== DETAILED TIMELINE ==========
    st.markdown("---")
    st.subheader("Key Events Timeline")
    
    # Calculate important dates
    timeseries = tables['timeseries'].copy()
    
    # A/C crossover date (when C > A)
    croisement = timeseries[timeseries['variant_C'] > timeseries['variant_A']]['date'].min()
    
    # Date when C > 50%
    dominance_50 = timeseries[timeseries['variant_C'] > 50]['date'].min()
    
    # Date when C > 90%
    dominance_90 = timeseries[timeseries['variant_C'] > 90]['date'].min()
    
    # Display timeline
    col_t1, col_t2, col_t3, col_t4 = st.columns(4)
    
    with col_t1:
        st.metric(
            "Analysis Start",
            timeseries['date'].min().strftime('%d/%m/%Y'),
            delta="Variant A dominant"
        )
    
    with col_t2:
        if croisement:
            st.metric(
                "A/C Crossover",
                croisement.strftime('%d/%m/%Y'),
                delta="Tipping point"
            )
    
    with col_t3:
        if dominance_50:
            st.metric(
                "C > 50%",
                dominance_50.strftime('%d/%m/%Y'),
                delta="Dominance established"
            )
    
    with col_t4:
        if dominance_90:
            st.metric(
                "C > 90%",
                dominance_90.strftime('%d/%m/%Y'),
                delta="Total hegemony"
            )

# ========== TEXTUAL ANALYSIS ==========
    st.markdown("---")
    st.subheader("Transition Analysis")
    
    col_left, col_right = st.columns(2)
    
    with col_left:
        st.markdown("""
        ### Decline of Variants A and B
        
        Variant A (Alpha), dominant at the beginning of the study period with approximately 16% 
        of cases, rapidly declined to disappear almost completely by the end of July. 
        
        Variant B (Beta) remained minority throughout the period, never exceeding 
        2% at the national level. Its epidemic profile suggests unfavorable competition 
        against more transmissible variants.
        
        This rapid extinction of variants A and B testifies to the massive selective advantage 
        conferred by Delta variant mutations.
        """)
    
    with col_right:
        st.markdown(f"""
        ### Ascension of Variant C
        
        Variant C (Delta) presents an inverse trajectory: from only 4% in early June, 
        it rapidly reaches 90% mid-July, then stabilizes above 95% until December 2021.
        
        This lightning progression is explained by transmissibility estimated at +60% compared 
        to the Alpha variant. On average over the period, variant C represents **{taux_c_moyen:.1f}%** of cases.
        
        The stability observed from August to December 2021 indicates quasi-total dominance of the Delta variant 
        over French territory, until the emergence of Omicron in late 2021.
        """)