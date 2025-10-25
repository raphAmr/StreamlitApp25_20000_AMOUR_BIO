import streamlit as st
import plotly.graph_objects as go

# Palette de couleurs
COLORS = {
    'variant_A': '#3498db',  # Bleu
    'variant_B': '#e74c3c',  # Rouge
    'variant_C': '#2ecc71',  # Vert
}

def line_chart(data):
    """Graphique d'évolution temporelle des variants"""
    if data.empty:
        st.warning("Aucune donnée disponible")
        return
    
    fig = go.Figure()
    
    # Variant A
    fig.add_trace(go.Scatter(
        x=data['date'], 
        y=data['variant_A'],
        name='Variant A',
        line=dict(color=COLORS['variant_A'], width=2),
        fill='tozeroy',
        fillcolor='rgba(52, 152, 219, 0.2)'
    ))
    
    # Variant B
    fig.add_trace(go.Scatter(
        x=data['date'], 
        y=data['variant_B'],
        name='Variant B',
        line=dict(color=COLORS['variant_B'], width=2),
        fill='tozeroy',
        fillcolor='rgba(231, 76, 60, 0.2)'
    ))
    
    # Variant C
    fig.add_trace(go.Scatter(
        x=data['date'], 
        y=data['variant_C'],
        name='Variant C',
        line=dict(color=COLORS['variant_C'], width=2),
        fill='tozeroy',
        fillcolor='rgba(46, 204, 113, 0.2)'
    ))
    
    fig.update_layout(
        title="Évolution Nationale des Taux Moyens de Variants",
        xaxis_title="Date",
        yaxis_title="Taux Moyen (%)",
        hovermode='x unified',
        height=500,
        template='plotly_white',
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="right",
            x=1
        )
    )
    
    st.plotly_chart(fig, width='stretch') 

def bar_chart(data):
    """Graphique en barres - Top 10 départements"""
    if data.empty:
        st.warning("Aucune donnée disponible")
        return
    
    # Top 10 départements par variant C
    top10 = data.nlargest(10, 'variant_C').sort_values('variant_C', ascending=True)
    
    fig = go.Figure()
    
    fig.add_trace(go.Bar(
        y=top10['departement'],
        x=top10['variant_C'],
        orientation='h',
        marker_color=COLORS['variant_C'],
        text=top10['variant_C'].round(1),
        textposition='outside'
    ))
    
    fig.update_layout(
        title="Top 10 Départements - Taux Variant C (Dernière Semaine)",
        xaxis_title="Taux (%)",
        yaxis_title="Département",
        height=400,
        template='plotly_white'
    )
    
    st.plotly_chart(fig, width='stretch') 

def map_chart(data):
    """Carte (placeholder pour l'instant)"""
    st.info("🗺️ Carte géographique - À implémenter avec GeoJSON")
    
    # Affichage des données pour vérification
    if not data.empty:
        st.dataframe(data.head(10), width='stretch')  