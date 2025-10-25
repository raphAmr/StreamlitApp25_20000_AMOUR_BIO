import streamlit as st

def render(df, tables):
    st.title("The Race of COVID-19 Variants in France")
    
    st.markdown("---")
    
# ========== CONTEXT ==========
    st.header("Context")
    
    st.markdown("""
    Between May 2021 and January 2022, France experienced a major transformation of its 
    epidemic landscape with the successive arrival of new SARS-CoV-2 variants. 
    This period notably marks the emergence and rapid dominance of the Delta variant, 
    which supplanted previous variants within a few weeks.
    """)
    
# ========== THREE VARIANTS ==========
    st.markdown("---")
    st.header("Three Variants Under Study")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        <div style="background-color: #e3f2fd; padding: 20px; border-radius: 10px; border-left: 5px solid #2196F3;">
            <h3 style="color: #1976D2; margin-top: 0;">Variant A</h3>
            <p style="font-weight: bold; color: #1565C0;">Alpha (B.1.1.7)</p>
            <ul style="color: #424242;">
                <li>Identified in the UK late 2020</li>
                <li>50% increased transmissibility</li>
                <li>Dominant in France spring 2021</li>
                <li>Key mutation: N501Y</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div style="background-color: #ffebee; padding: 20px; border-radius: 10px; border-left: 5px solid #f44336;">
            <h3 style="color: #c62828; margin-top: 0;">Variant B</h3>
            <p style="font-weight: bold; color: #b71c1c;">Beta (B.1.351)</p>
            <ul style="color: #424242;">
                <li>Identified in South Africa early 2021</li>
                <li>Partial immune escape</li>
                <li>Remained minority in France</li>
                <li>Key mutations: E484K, K417N</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div style="background-color: #e8f5e9; padding: 20px; border-radius: 10px; border-left: 5px solid #4CAF50;">
            <h3 style="color: #2e7d32; margin-top: 0;">Variant C</h3>
            <p style="font-weight: bold; color: #1b5e20;">Delta (B.1.617.2)</p>
            <ul style="color: #424242;">
                <li>Identified in India late 2020</li>
                <li>60% increased transmissibility vs Alpha</li>
                <li>Globally dominant from summer 2021</li>
                <li>Key mutations: L452R, T478K</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
    
# ========== OBJECTIVES ==========
    st.markdown("---")
    st.header("Dashboard Objectives")
    
    st.markdown("""    
    **1. National temporal dynamics**  
    How did the three variants succeed each other at the national level? What was the transition speed?
    
    **2. Geographic disparities**  
    Did all departments follow the same trajectory? Are there significant differences between territories?
    
    **3. Public health implications**  
    What lessons can be learned to anticipate and manage future epidemic waves?
    """)
    
# ========== DATA ==========
    st.markdown("---")
    st.header("Data Used")
    
    col_data1, col_data2 = st.columns([2, 1])
    
    with col_data1:
        st.markdown("""
        **Source**: Santé Publique France (data.gouv.fr)
        
        **Period covered**: From May 31, 2021 to January 2, 2022 (32 weeks)
        
        **Geographic coverage**: 104 French departments
        """)
    
# ========== METHODOLOGY AND LIMITATIONS ==========
    st.markdown("---")
    st.header("Methodology and Limitations")
    
    col_meth1, col_meth2 = st.columns(2)
    
    with col_meth1:
        st.markdown("""
        **Detection method**
        
        The data comes from RT-PCR screening, a technique that identifies variants 
        by detecting certain characteristic mutations without requiring complete genome 
        sequencing. This rapid and cost-effective approach can be deployed at large scale.
        
        Results are aggregated weekly by department, allowing tracking of variant 
        evolution over time and space.
        """)
    
    with col_meth2:
        st.markdown("""
        **Points of attention**
        
        Screening rates vary by department (between 30% and 90% of positive tests). 
        Departments with low screening rates may present less robust estimates.
        
        This analysis focuses solely on virological data. Other factors influencing 
        spread (population density, mobility, vaccination, health measures) are not 
        taken into account here.
        """)
    
    # ========== USER GUIDE ==========
    st.markdown("---")
    st.header("Dashboard Navigation")
    
    st.markdown("""
    This dashboard is organized into four sections accessible via the sidebar:
    """)
    
    col_nav1, col_nav2 = st.columns(2)
    
    with col_nav1:
        st.markdown("""
        **National Evolution**  
        Overview of the transition between variants at the national level. 
        Identifies key dates and replacement speed, as well as a general 
        overview of the study.
        
        **France Map**  
        Interactive visualization of geographic spread. Use the time slider 
        to observe weekly evolution and switch variants to compare their 
        diffusion, especially variant C which is very present in France.
        """)
    
    with col_nav2:
        st.markdown("""
        **In-Depth Analysis**  
        Detailed comparisons between departments and propagation heatmap. 
        Ideal for identifying geographic patterns or specific departmental 
        trajectories, especially for variants A and B, less visible on the 
        interactive map.
        
        **Conclusions**  
        Summary of main findings and perspectives on epidemiological 
        surveillance of variants.
        """)
    
    st.markdown("---")
    st.caption("Data Visualization - EFREI Paris - 2025")