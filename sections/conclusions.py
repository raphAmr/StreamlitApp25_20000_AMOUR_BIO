import streamlit as st

def render(df, tables):
    st.title("Conclusions and Perspectives")
    
    st.markdown("""
    This analysis of COVID-19 variant propagation in France between June 
    and December 2021 reveals remarkable epidemic dynamics, with important implications 
    for surveillance and management of future epidemic waves.
    """)
    
# ========== KEY FINDINGS ==========
    st.markdown("---")
    st.header("Key Findings")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        ### Replacement Dynamics
        
        **Ultra-rapid transition**
        
        The Delta variant (C) supplanted Alpha (A) and Beta (B) in just 6 to 8 weeks, 
        illustrating how quickly a more transmissible variant can establish itself 
        in a competitive viral ecosystem.
        
        **Massive selective advantage**
        
        With transmissibility estimated at +60% compared to Alpha, Delta benefits 
        from a decisive competitive advantage. This fitness difference explains the near-extinction 
        of previous variants within a few weeks.
        
        **National homogeneity**
        
        All French departments follow a similar trajectory, with a maximum gap 
        of only 2 to 3 weeks between the earliest and latest territories. 
        This synchronization suggests rapid national-scale diffusion, probably 
        facilitated by inter-departmental mobility.
        """)
    
    with col2:
        st.markdown("""
        ### Post-Dominance Stability
        
        **Prolonged maintenance**
        
        Once established above 95% prevalence, the Delta variant maintains this dominance 
        for 6 consecutive months (August 2021 - December 2021), testifying to the absence of significant 
        viral competition during this period.
        
        **Early warning signal**
        
        The slight decline observed in late December 2021 (drop from 100% to ~92%) probably constitutes 
        an early signal of Omicron's arrival, an even more transmissible variant that would 
        in turn supplant Delta in early 2022.
        
        **Implications for surveillance**
        
        These observations highlight the importance of continuous and reactive genomic surveillance, 
        capable of rapidly detecting the emergence of new variants with transmission advantage.
        """)
    
# ========== STUDY LIMITATIONS ==========
    st.markdown("---")
    st.header("Study Limitations")
    
    st.warning("""
    **Methodological limitations**
    
    - RT-PCR screening is less precise than complete genome sequencing
    - Data representativeness depends on departmental screening rate (variable from 30% to 90%)
    - Weekly aggregation smooths intra-week variations and may mask certain rapid dynamics
    - Publication delay of 5 to 7 days between test and data availability
    
    **Missing contextual data**
    
    This analysis does not take into account several important factors influencing spread:
    - Population density and departmental demographic characteristics
    - Vaccination rates and vaccine coverage by territory
    - Local health measures (lockdowns, curfews, restrictions)
    - Inter-departmental mobility flows
    - Behavioral factors and adherence to barrier gestures
    """)
    
# ========== GENERAL CONCLUSION ==========
    st.markdown("---")
    
    st.success("""
    ### General Conclusion
    
    The analysis of the June 2021 - December 2021 period illustrates the capacity of a variant 
    with significant transmissibility advantage to rapidly establish itself at the national scale, 
    independently of geographic disparities. This ultra-rapid transition 
    highlights the crucial importance of reactive genomic surveillance and anticipated communication 
    to limit spread as much as possible.
    
    Delta's prolonged dominance for 6 months also reminds us that apparent 
    epidemic stability can be rapidly disrupted by the emergence of a new more 
    competitive variant, as demonstrated by Omicron's arrival in late 2021.
    """)
    
    st.markdown("---")
    st.caption("Data Visualization - EFREI Paris - 2025")