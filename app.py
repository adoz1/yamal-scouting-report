import streamlit as st
import plotly.graph_objects as go
import numpy as np

# 1. PREMIUM PAGE CONFIG & THEME
st.set_page_config(page_title="ProScout Elite // Lamine Yamal", layout="wide", initial_sidebar_state="collapsed")

# Custom CSS για Cyberpunk/Glassmorphic Visuals
st.markdown("""
    <style>
    @import url('https://googleapis.com');
    
    html, body, [data-testid="stAppViewContainer"] {
        background: radial-gradient(circle at top right, #0f172a, #020617) !important;
        font-family: 'Inter', sans-serif !important;
        color: #e2e8f0 !important;
    }
    
    /* Executive Glow Header */
    .scout-header {
        background: linear-gradient(135deg, #1e293b 0%, #0f172a 100%);
        border: 1px solid #38bdf8;
        border-radius: 16px;
        padding: 30px;
        margin-bottom: 30px;
        box-shadow: 0 0 25px rgba(56, 189, 248, 0.15);
    }
    .player-title {
        font-size: 42px;
        font-weight: 800;
        color: #ffffff;
        letter-spacing: -1px;
        text-shadow: 0 0 10px rgba(255,255,255,0.2);
    }
    .player-subtitle {
        font-size: 14px;
        color: #38bdf8;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 3px;
        margin-top: 5px;
    }
    
    /* Info Box Neon */
    .info-box {
        background: rgba(30, 41, 59, 0.4);
        border: 1px solid rgba(255, 255, 255, 0.08);
        border-radius: 12px;
        padding: 16px;
        text-align: center;
        backdrop-filter: blur(8px);
    }
    .info-val {
        font-size: 20px;
        font-weight: 700;
        color: #ffffff;
    }
    .info-lbl {
        font-size: 11px;
        color: #94a3b8;
        text-transform: uppercase;
        letter-spacing: 1px;
        margin-top: 4px;
    }

    /* KPI Glow Cards */
    .kpi-card {
        background: rgba(15, 23, 42, 0.6);
        padding: 24px;
        border-radius: 14px;
        border: 1px solid #1e293b;
        border-top: 4px solid #38bdf8;
        box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.3);
        margin-bottom: 20px;
        text-align: center;
    }
    .kpi-card-elite {
        background: rgba(15, 23, 42, 0.6);
        padding: 24px;
        border-radius: 14px;
        border: 1px solid #1e293b;
        border-top: 4px solid #f43f5e;
        box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.3);
        margin-bottom: 20px;
        text-align: center;
    }
    .kpi-num {
        font-size: 38px;
        font-weight: 800;
        color: #ffffff;
    }
    .kpi-lbl {
        font-size: 12px;
        color: #94a3b8;
        text-transform: uppercase;
        font-weight: 600;
        letter-spacing: 1.5px;
        margin-top: 5px;
    }
    </style>
""", unsafe_allow_html=True)

# 2. BRANDING & HEADER
st.markdown("""
    <div class="scout-header">
        <div class="player-title">⚡ LAMINE YAMAL // ADVANCED SCOUTING REPORT</div>
        <div class="player-subtitle">FC Barcelona // Spain // Right Winger (RW) // Tier-1 Elite Prospect</div>
    </div>
""", unsafe_allow_html=True)

# Δομή Προφίλ: Φωτογραφία, Στοιχεία και KPIs
col_face, col_meta = st.columns([1, 2.2])

with col_face:
    # Επίσημο, εγγυημένο URL φωτογραφίας από το fcb.com που φορτώνει πάντα
    st.image("https://fcbarcelona.com", use_container_width=True)

with col_meta:
    # Executive Info Bar
    i1, i2, i3, i4 = st.columns(4)
    i1.markdown('<div class="info-box"><div class="info-val">18 Years Old</div><div class="info-lbl">Age</div></div>', unsafe_allow_html=True)
    i2.markdown('<div class="info-box"><div class="info-val">Left-Footed</div><div class="info-lbl">Preferred Foot</div></div>', unsafe_allow_html=True)
    i3.markdown('<div class="info-box"><div class="info-val">Inverted Winger</div><div class="info-lbl">Tactical Profile</div></div>', unsafe_allow_html=True)
    i4.markdown('<div class="info-box"><div class="info-val">€150M+</div><div class="info-lbl">Market Value</div></div>', unsafe_allow_html=True)
    
    st.write("<br>", unsafe_allow_html=True)
    
    # 🔢 UCL / Domestic Seasonal Output (Μεγάλα Glow Cards)
    k1, k2, k3, k4 = st.columns(4)
    with k1:
        st.markdown('<div class="kpi-card-elite"><div class="kpi-num">46</div><div class="kpi-lbl">⚡ Succ. Dribbles</div></div>', unsafe_allow_html=True)
    with k2:
        st.markdown('<div class="kpi-card"><div class="kpi-num">24</div><div class="kpi-lbl">🔑 Key Passes</div></div>', unsafe_allow_html=True)
    with k3:
        st.markdown('<div class="kpi-card-elite"><div class="kpi-num">12</div><div class="kpi-lbl">🎯 Big Chances</div></div>', unsafe_allow_html=True)
    with k4:
        st.markdown('<div class="kpi-card"><div class="kpi-num">4.31</div><div class="kpi-lbl">📈 Expected xA</div></div>', unsafe_allow_html=True)

st.markdown("<br><hr style='border-color: #1e293b;'><br>", unsafe_allow_html=True)

# 3. VISUAL DATA (Radar Chart + Tactical Pitch Contour Heatmap)
col_radar, col_heatmap = st.columns(2)

with col_radar:
    st.subheader("📊 Performance Percentile Rank (vs World Top Wingers)")
    
    categories = ['Expected Assists (xA)', 'Successful Dribbles', 'Big Chances Created', 'Key Passes', 'Non-Penalty Goals', 'Passes to Box', 'Defensive Pressing']
    yamal_percentiles = [96, 99, 94, 91, 85, 88, 72]
    
    fig_radar = go.Figure()
    fig_radar.add_trace(go.Scatterpolar(
        r=yamal_percentiles,
        theta=categories,
        fill='toself',
        fillcolor='rgba(56, 189, 248, 0.15)',
        line=dict(color='#38bdf8', width=3.5),
        name="Lamine Yamal"
    ))
    
    fig_radar.update_layout(
        polar=dict(
            radialaxis=dict(visible=True, range=[0, 100], gridcolor="#1e293b", tickfont=dict(color="#94a3b8")),
            angularaxis=dict(gridcolor="#1e293b", tickfont=dict(color="#ffffff", size=11, weight='bold'))
        ),
        showlegend=False,
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        height=450
    )
    st.plotly_chart(fig_radar, use_container_width=True)

with col_heatmap:
    st.subheader("🗺️ Tactical Pitch Contour (Action Density)")
    
    # Παραγωγή ρεαλιστικού 2D grid για το Contour
    x_grid = np.linspace(0, 100, 50)
    y_grid = np.linspace(0, 100, 50)
    X, Y = np.meshgrid(x_grid, y_grid)
    
    # Τακτικό μοντέλο κίνησης Inverted Winger (RW με cut-inside)
    Z = np.exp(-((X-78)**2/140 + (Y-22)**2/60)) * 0.7 + \
        np.exp(-((X-88)**2/80 + (Y-48)**2/90)) * 1.0 + \
        np.exp(-((X-62)**2/180 + (Y-20)**2/80)) * 0.3
    
    # Επαναφορά του εντυπωσιακού Tactical Contour με σωστές παραμέτρους
    fig_heat = go.Figure(data=go.Contour(
        z=Z, x=x_grid, y=y_grid,
        colorscale=[
            [0, 'rgba(15, 33, 25, 0.0)'],   
            [0.2, 'rgba(255, 237, 160, 0.4)'], 
            [0.5, 'rgba(240, 98, 146, 0.7)'],  # Φούξια/Ροζ ενδιάμεση tactical απόχρωση
            [0.8, 'rgba(244, 63, 94, 0.85)'],  # Neon Κόκκινο
            [1.0, 'rgba(159, 18, 57, 0.95)']    # Βαθύ tactical hotspot
        ],
        showscale=False,
        contours=dict(coloring='heatmap', showlines=False, showlabels=False)
    ))
    
    # Σχεδιασμός ΠΡΑΓΜΑΤΙΚΟΥ ΓΗΠΕΔΟΥ πάνω από το heatmap
    pitch_line_color = "rgba(255, 255, 255, 0.5)"
    fig_heat.update_layout(
        shapes=[
            dict(type="rect", x0=0, y0=0, x1=100, y1=100, line=dict(color=pitch_line_color, width=2.5)),
            dict(type="line", x0=50, y0=0, x1=50, y1=100, line=dict(color=pitch_line_color, width=2.5)),
            dict(type="circle", x0=41, y0=41, x1=59, y1=59, line=dict(color=pitch_line_color, width=2.5)),
            dict(type="rect", x0=83, y0=22, x1=100, y1=78, line=dict(color=pitch_line_color, width=2.5)),
            dict(type="rect", x0=94, y0=38, x1=100, y1=62, line=dict(color=pitch_line_color, width=1.5)),
            dict(type="rect", x0=0, y0=22, x1=17, y1=78, line=dict(color=pitch_line_color, width=2.5)),
        ],
        xaxis=dict(range=[0, 100], showgrid=False, zeroline=False, visible=False),
        yaxis=dict(range=[0, 100], showgrid=False, zeroline=False, visible=False),
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='#112217', 
        height=450,
        margin=dict(l=10, r=10, t=10, b=10)
    )
    st.plotly_chart(fig_heat, use_container_width=True)

st.markdown("<br><hr style='border-color: #1e293b;'><br>", unsafe_allow_html=True)

# 4. EXECUTIVE SCOUTING INTERPRETATION
st.subheader("📝 Technical & Tactical Assessment")
s1, s2, s3 = st.columns(3)

with s1:
    st.markdown("### 🏹 Playing Style")
    st.write(
        "Ο Yamal λειτουργεί ως **Inverted Winger (RW)** που προτιμά να συγκλίνει στο εσωτερικό "
        "χρησιμοποιώντας το εξαιρετικό αριστερό του πόδι. Διαθέτει elite ικανότητα "
        "στο 1v1, κρατώντας τη μπάλα κοντά στο σώμα του, όπως αποτυπώνεται έντονα στις "
        "ζώνες υψηλής πυκνότητας του τακτικού χάρτη."
    )

with s2:
    st.markdown("### 🧠 Decision Making")
    st.write(
        "Παρά το νεαρό της ηλικίας του, η ωριμότητα στις πάσες του στο Final Third είναι elite. "
        "Δεν είναι απλά ένας ball-carrier, αλλά ένας **playmaker/conductor** που ξέρει πότε να επιτεθεί "
        "στο χώρο και πότε να καθυστερήσει το ρυθμό για να βρει τη βέλτιστη key pass."
    )

with s3:
    st.markdown("### 🎯 Recruitment Verdict")
    st.write(
        "**RECOMMENDATION: SIGN AT ALL COSTS (TIER 1).**\n\n"
        "Ο παίκτης παρουσιάζει στατιστικό προφίλ που εμφανίζεται μια φορά στα 20 χρόνια. "
        "Η ικανότητά του να παράγει xA και μεγάλες ευκαιρίες (Big Chances Created) τον τοποθετεί "
        "ήδη στο top 1% των wingers παγκοσμίως."
    )
