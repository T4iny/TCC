import streamlit as st
from google import genai
from api import buscar_destinos

st.set_page_config(
    page_title="Seu Destino Ideal",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;700;800&display=swap');

/* Global Font & Background */
html, body, [class*="css"], .stApp {
    font-family: 'Plus Jakarta Sans', sans-serif !important;
    background-color: #f8f9fa;
    color: #191c1d;
}

/* Header styling */
.main-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 10px 0px 20px 0px;
    border-bottom: 1px solid #e7e8e9;
    margin-bottom: 30px;
}
.header-logo {
    font-size: 38px;
    font-weight: 800;
    color: #005d90;
    letter-spacing: -0.02em;
    text-decoration: none;
    line-height: 1.1;
}
.header-icons {
    display: flex;
    gap: 20px;
    font-size: 20px;
    color: #404850;
}

/* Sidebar overrides */
section[data-testid="stSidebar"] {
    background-color: #edeeef !important;
    border-right: 1px solid #e1e3e4;
    padding-top: 10px;
    width: 400px;
}

/* Interests chips style */
.interest-title {
    font-size: 14px;
    font-weight: 700;
    color: #191c1d;
    margin-bottom: 10px;
}
.chip-container {
    display: flex;
    flex-wrap: wrap;
    gap: 8px;
    margin-bottom: 25px;
}

/* ── INTEREST CHIPS (sidebar buttons only) ── */
section[data-testid="stSidebar"] .stButton button {
    background: transparent !important;
    border: 1.5px solid #bfc7d1 !important;
    color: #404850 !important;
    border-radius: 9999px !important;
    font-weight: 600 !important;
    font-size: 13px !important;
    padding: 6px 12px !important;
    transition: background 0.18s, color 0.18s, border-color 0.18s !important;
    box-shadow: none !important;
    width: 100% !important;
}
section[data-testid="stSidebar"] .stButton button:hover {
    border-color: #0077b6 !important;
    color: #0077b6 !important;
    background: rgba(0, 119, 182, 0.06) !important;
    transform: none !important;
}
/* Selected chip uses kind=primary */
section[data-testid="stSidebar"] .stButton button[kind="primaryFormSubmit"],
section[data-testid="stSidebar"] .stButton button[data-testid="baseButton-primary"],
section[data-testid="stSidebar"] .stButton button[data-testid="stBaseButton-primary"] {
    background-color: #0077b6 !important;
    color: #ffffff !important;
    border-color: #0077b6 !important;
}
section[data-testid="stSidebar"] .stButton button[data-testid="baseButton-primary"]:hover,
section[data-testid="stSidebar"] .stButton button[data-testid="stBaseButton-primary"]:hover {
    background-color: #005d90 !important;
    border-color: #005d90 !important;
    color: #ffffff !important;
}

/* Budget Card Container */
.budget-card {
    background-color: #ffffff;
    border-radius: 16px;
    padding: 16px;
    border: 1px solid #e1e3e4;
    margin-bottom: 25px;
    box-shadow: 0px 4px 12px rgba(0, 0, 0, 0.02);
}

/* Main Area Elements */
.main-title {
    font-size: 40px;
    font-weight: 800;
    color: #191c1d;
    line-height: 1.2;
    letter-spacing: -0.02em;
    margin-bottom: 8px;
}
.main-subtitle {
    font-size: 18px;
    color: #404850;
    line-height: 1.6;
    margin-bottom: 30px;
}

/* Custom Text Area */
.stTextArea textarea {
    border-radius: 16px !important;
    border: 1px solid #bfc7d1 !important;
    padding: 15px !important;
    font-size: 16px !important;
    background-color: #ffffff !important;
}
.stTextArea textarea:focus {
    border-color: #0077b6 !important;
    box-shadow: 0 0 0 1px #0077b6 !important;
}

/* ── BUSCAR DESTINOS BUTTON (main area only) ── */
section:not([data-testid="stSidebar"]) .stButton button {
    background-color: #FF5740 !important;
    color: white !important;
    font-weight: 700 !important;
    font-size: 18px !important;
    padding: 12px 35px !important;
    border-radius: 9999px !important;
    border: none !important;
    box-shadow: 0px 4px 10px rgba(255, 87, 64, 0.3) !important;
    transition: all 0.2s ease-in-out !important;
    float: right;
    margin-top: 15px;
}
section:not([data-testid="stSidebar"]) .stButton button:hover {
    transform: scale(1.03) !important;
    background-color: #e54e39 !important;
    box-shadow: 0px 6px 15px rgba(255, 87, 64, 0.45) !important;
}

/* Hero Banner Card */
.hero-banner {
    position: relative;
    background-image: url('https://images.unsplash.com/photo-1470071459604-3b5ec3a7fe05?auto=format&fit=crop&w=1200&q=80');
    background-size: cover;
    background-position: center;
    border-radius: 24px;
    height: 380px;
    width: 100%;
    margin-top: 40px;
    overflow: hidden;
    box-shadow: 0px 10px 30px rgba(0, 93, 144, 0.08);
}
.hero-overlay-card {
    position: absolute;
    bottom: 24px;
    left: 24px;
    right: 24px;
    max-width: 550px;
    background: rgba(255, 255, 255, 0.75);
    backdrop-filter: blur(12px);
    -webkit-backdrop-filter: blur(12px);
    border-radius: 20px;
    padding: 24px;
    border: 1px solid rgba(255, 255, 255, 0.4);
}
.hero-overlay-title {
    font-size: 24px;
    font-weight: 800;
    color: #191c1d;
    margin-bottom: 12px;
}
.hero-overlay-subtitle {
    font-size: 14px;
    color: #404850;
    line-height: 1.6;
    margin-bottom: 16px;
}
.hero-badges {
    display: flex;
    gap: 16px;
    font-size: 14px;
    font-weight: 700;
}
.badge-item {
    display: flex;
    align-items: center;
    gap: 6px;
}
.badge-recommendation {
    color: #b8860b;
}
.badge-safety {
    color: #266449;
}
.hero-floating-btn {
    position: absolute;
    top: 24px;
    right: 24px;
    background: rgba(255, 255, 255, 0.3);
    backdrop-filter: blur(8px);
    border-radius: 50%;
    width: 48px;
    height: 48px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 20px;
    color: white;
    border: 1px solid rgba(255, 255, 255, 0.2);
}

/* Category Grid */
.category-section-title {
    font-size: 24px;
    font-weight: 700;
    color: #191c1d;
    margin-top: 40px;
    margin-bottom: 20px;
}
.category-card {
    background-color: white;
    border-radius: 16px;
    overflow: hidden;
    box-shadow: 0px 4px 15px rgba(0, 0, 0, 0.03);
    border: 1px solid #e7e8e9;
    transition: transform 0.2s ease;
}
.category-card:hover {
    transform: translateY(-5px);
}
.category-img {
    height: 250px;
    width: 100%;
    object-fit: cover;
}
.category-title {
    padding: 16px;
    font-size: 16px;
    font-weight: 700;
    color: #191c1d;
}

/* Sidebar navigation links */
.sidebar-link {
    display: flex;
    align-items: center;
    gap: 10px;
    padding: 10px 12px;
    color: #404850;
    text-decoration: none;
    font-weight: 500;
    font-size: 15px;
    border-radius: 8px;
    transition: background 0.2s;
}
.sidebar-link:hover {
    background-color: rgba(0, 0, 0, 0.05);
    color: #191c1d;
}

/* Fix sidebar container padding */
[data-testid="stSidebarUserContent"] {
    padding-top: 2rem !important;
}
</style>
""", unsafe_allow_html=True)

# ----------------- SESSION STATE -----------------

if 'selected_interests' not in st.session_state:
    st.session_state.selected_interests = set()  
if 'interest_error' not in st.session_state:
    st.session_state.interest_error = None

# ----------------- SIDEBAR -----------------
with st.sidebar:
    st.markdown('<div class="header-logo" style="margin-bottom: 30px;">Seu Destino Ideal</div>', unsafe_allow_html=True)
    st.markdown('<div class="interest-title">Interesses (Escolha até 5)</div>', unsafe_allow_html=True)
    
    if st.session_state.interest_error:
        st.error(st.session_state.interest_error)
    
    interests = [
        {"id": "Natureza", "label": "🏕️ Natureza"},
        {"id": "Cultura", "label": "🏛️ Cultura"},
        {"id": "Históricos", "label": "🛕 Históricos"},
        {"id": "Praia", "label": "🌊 Praia"},
        {"id": "Noite", "label": "🍷 Noite"},
        {"id": "Compras", "label": "🛍️ Compras"},
        {"id": "Luxo", "label": "✨ Luxo"},
        {"id": "Aventura", "label": "🧗 Aventura"},
        {"id": "Parques", "label": "🌲 Parques"},
        {"id": "Família", "label": "👨‍👩‍👧‍👦 Família"}
    ]
    
    cols = st.columns(2)
    for i, interest in enumerate(interests):
        col = cols[i % 2]
        is_selected = interest["id"] in st.session_state.selected_interests
        
        btn_type = "primary" if is_selected else "secondary"
        
        if col.button(interest["label"], key=f"interest_{interest['id']}", use_container_width=True, type=btn_type):
            if is_selected:
                st.session_state.selected_interests.remove(interest["id"])
                st.session_state.interest_error = None
                st.rerun()
            else:
                if len(st.session_state.selected_interests) < 5:
                    st.session_state.selected_interests.add(interest["id"])
                    st.session_state.interest_error = None
                    st.rerun()
                else:
                    st.session_state.interest_error = "Selecione apenas 5 interesses."
                    st.rerun()
                    
    st.markdown('<div style="height: 10px;"></div>', unsafe_allow_html=True)
    
    st.markdown('<div class="budget-card">', unsafe_allow_html=True)
    st.markdown('<div class="interest-title" style="margin-bottom: 0px;">Orçamento</div>', unsafe_allow_html=True)
    orcamento = st.slider(
        "Valor",
        min_value=500,
        max_value=100000,
        value=2500,
        step=100,
        format="$%d",
        label_visibility="collapsed"
    )
    
    st.markdown(
        f'<div style="display:flex; justify-content:space-between; font-size:12px; color:#404850; margin-bottom:15px; margin-top:-5px;">'
        f'<span>Min $500</span>'
        f'<span style="font-weight:700; color:#005d90;">${orcamento:,.2f}</span>'
        f'<span>Max $100.000+</span>'
        f'</div>',
        unsafe_allow_html=True
    )
    
    st.markdown('<div class="interest-title" style="margin-bottom: 5px;">Moeda</div>', unsafe_allow_html=True)
    moeda = st.selectbox(
        "Moeda",
        options=["Real(BRL)", "Dólar(USD)", "Euro(EUR)"],
        index=0,
        label_visibility="collapsed"
    )
    st.markdown('</div>', unsafe_allow_html=True)
    
    st.markdown('<div class="interest-title" style="margin-bottom: 5px;">Duração da Viagem (Dias)</div>', unsafe_allow_html=True)
    dias = st.text_input(
        "Duração da Viagem (Dias)",
        value="7",
        label_visibility="collapsed"
    )
    
    st.markdown('<div style="height: 10px;"></div>', unsafe_allow_html=True)
    
    st.markdown('<div class="interest-title" style="margin-bottom: 5px;">Região Desejada</div>', unsafe_allow_html=True)
    regiao = st.selectbox(
        "Região Desejada",
        options=["Qualquer região", "Europa", "América do Sul", "América do Norte", "Ásia", "África", "Oceania"],
        index=0,
        label_visibility="collapsed"
    )

    st.markdown('<div style="height: 50px; border-bottom: 1px solid #bfc7d1; margin-bottom: 15px;"></div>', unsafe_allow_html=True)


# ----------------- MAIN AREA -----------------

st.markdown('<div class="main-title">Para onde sua curiosidade te leva hoje?</div>', unsafe_allow_html=True)
st.markdown('<div class="main-subtitle">Defina suas preferências e deixe nossa inteligência artificial planejar a viagem dos seus sonhos com curadoria exclusiva.</div>', unsafe_allow_html=True)

st.markdown('<div class="interest-title" style="font-size: 16px;">Preferências Específicas</div>', unsafe_allow_html=True)
preferencias = st.text_area(
    "Preferências Específicas",
    placeholder="Ex: Procuro um lugar romântico com vista para o mar e   boas trilhas para caminhada...",
    height=120,
    label_visibility="collapsed"
)

if st.button("Buscar Destinos 🔍"):

    if not st.session_state.selected_interests:
        st.warning("Selecione pelo menos um interesse.")
        st.stop()

    try:

        with st.spinner("Buscando destinos ideais..."):

            destinos = buscar_destinos(
                api=st.secrets["GEMINI_API_KEY"],
                interesses=list(st.session_state.selected_interests),
                preferencias=preferencias,
                orcamento=orcamento,
                moeda=moeda,
                dias=int(dias),
                regiao=regiao
            )

        st.success("Destinos encontrados!")

        for destino in destinos:

            st.divider()

            st.subheader(destino.nome_local)

            col_score, col_nivel = st.columns(2)
            with col_score:
                st.metric(
                    "Pontuação de Compatibilidade",
                    f"{destino.pontuacao_compatibilidade}%"
                )
            with col_nivel:
                st.metric(
                    "Nível de Compatibilidade",
                    destino.nivel_compatibilidade
                )

            st.write(destino.descricao)

            st.markdown("### Roteiro")

            for roteiro in destino.roteiro:
                st.write(roteiro)

            st.markdown(
                f"**Custo estimado:** {destino.custo_estimado:,.2f} {moeda}"
            )

    except Exception as e:
        st.error(f"Erro ao buscar destinos: {e}")

# ── Sempre visível ──────────────────────────────────────────

st.markdown('<div style="clear: both;"></div>', unsafe_allow_html=True)

st.markdown("""
<div class="hero-banner">
    <div class="hero-floating-btn">✈️</div>
    <div class="hero-overlay-card">
        <div class="hero-overlay-title">Sua próxima aventura começa aqui.</div>
        <div class="hero-overlay-subtitle">Ajuste os filtros na lateral e descreva o clima da viagem. Nossa IA cruzará milhares de dados para encontrar o refúgio perfeito para você.</div>
        <div class="hero-badges">
            <span class="badge-item badge-recommendation">⭐ Recomendações Premium</span>
            <span class="badge-item badge-safety">🛡️ Destinos Seguros</span>
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

st.markdown('<div class="category-section-title">Categorias em Alta</div>', unsafe_allow_html=True)

cat_cols = st.columns(3)

categories = [
    {
        "title": "Paraísos Tropicais",
        "img": "https://images.unsplash.com/photo-1507525428034-b723cf961d3e?auto=format&fit=crop&w=1200&q=90"
    },
    {
        "title": "Herança Europeia",
        "img": "https://images.unsplash.com/photo-1502602898657-3e91760cbb34?auto=format&fit=crop&w=1200&q=90"
    },
    {
        "title": "Metrópoles Vibrantes",
        "img": "https://images.unsplash.com/photo-1477959858617-67f85cf4f1df?auto=format&fit=crop&w=1200&q=90"
    }
]

for idx, cat in enumerate(categories):
    with cat_cols[idx]:
        st.markdown(f"""
        <div class="category-card">
            <img class="category-img" src="{cat['img']}" alt="{cat['title']}">
            <div class="category-title">{cat['title']}</div>
        </div>
        """, unsafe_allow_html=True)