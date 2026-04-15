"""
app.py — PharmaLife Sales Intelligence Dashboard
Laboratorios PharmaLife S.A.S. · Q1 2026 BI Report
Eunoia Consulting · Analista: Fayder Arroyo Herazo
Revision: v1.1 - Color Fix
"""

import sys
import os
sys.path.insert(0, os.path.dirname(__file__))

import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
import warnings
warnings.filterwarnings("ignore")

# ─────────────────────────────────────────────
# CONFIG DE PÁGINA
# ─────────────────────────────────────────────
st.set_page_config(
    layout="wide",
    page_title="PharmaLife · Sales Intelligence",
    page_icon="💊",
    initial_sidebar_state="expanded",
)

# ─────────────────────────────────────────────
# PALETA CORPORATIVA PHARMALIFE
# ─────────────────────────────────────────────
TEAL        = "#008B7D"
TEAL_DARK   = "#005F54"
TEAL_LIGHT  = "#E6F4F2"
TEAL_MID    = "#4DB8AE"
ORANGE      = "#E96C24"
ORANGE_DARK = "#C4521A"
ORANGE_LIGHT= "#FDF0E9"
DARK        = "#1A2332"
MID         = "#64748B"
LIGHT_BG    = "#F8FAFD"
WHITE       = "#FFFFFF"
SUCCESS     = "#22C55E"
WARNING_COL = "#F59E0B"
DANGER      = "#EF4444"

SEMAFORO_COLORS = {
    "Cumplido":   SUCCESS,
    "En Riesgo":  WARNING_COL,
    "Incumplido": DANGER,
}

# ─────────────────────────────────────────────
# CSS GLOBAL – IDENTIDAD PHARMALIFE
# ─────────────────────────────────────────────
st.markdown(f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700;800&display=swap');

html, body, [class*="css"], [data-testid="stAppViewContainer"] {{
    font-family: 'Poppins', sans-serif !important;
    background-color: {LIGHT_BG} !important;
    color: {DARK} !important;
}}
#MainMenu, footer {{ display: none !important; }}
.block-container {{ padding: 1.5rem 2rem 2rem 2rem !important; max-width: 1400px !important; }}

/* ── HEADER PRINCIPAL ── */
.pl-header {{
    background: linear-gradient(135deg, {TEAL_DARK} 0%, {TEAL} 50%, {TEAL_MID} 100%);
    border-radius: 16px;
    padding: 28px 36px;
    margin-bottom: 24px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    box-shadow: 0 8px 32px rgba(0,139,125,0.25);
}}
.pl-header-left h1 {{
    font-size: 1.8rem; font-weight: 800;
    color: white; margin: 0 0 4px 0; letter-spacing: -0.02em;
}}
.pl-header-left p {{
    font-size: 0.88rem; color: rgba(255,255,255,0.75); margin: 0;
}}
.pl-header-right {{
    text-align: right;
}}
.pl-badge {{
    background: rgba(255,255,255,0.15);
    border: 1px solid rgba(255,255,255,0.3);
    border-radius: 999px;
    padding: 6px 16px;
    font-size: 0.78rem;
    font-weight: 600;
    color: white;
    display: inline-block;
    margin-bottom: 8px;
    backdrop-filter: blur(8px);
}}
.pl-date {{
    font-size: 0.78rem; color: rgba(255,255,255,0.6);
}}

/* ── KPI CARDS ── */
.kpi-grid {{
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 16px;
    margin-bottom: 24px;
}}
.kpi-card {{
    background: white;
    border-radius: 14px;
    padding: 20px 22px;
    border: 1px solid #E2E8F0;
    box-shadow: 0 2px 8px rgba(0,0,0,0.05);
    position: relative;
    overflow: hidden;
    transition: transform 0.2s, box-shadow 0.2s;
}}
.kpi-card::before {{
    content: '';
    position: absolute;
    top: 0; left: 0; right: 0;
    height: 4px;
    border-radius: 14px 14px 0 0;
}}
.kpi-card.teal::before   {{ background: {TEAL}; }}
.kpi-card.orange::before {{ background: {ORANGE}; }}
.kpi-card.success::before{{ background: {SUCCESS}; }}
.kpi-card.danger::before {{ background: {DANGER}; }}
.kpi-card.warning::before{{ background: {WARNING_COL}; }}

.kpi-icon {{ font-size: 1.6rem; margin-bottom: 8px; }}
.kpi-label {{
    font-size: 0.68rem; font-weight: 700;
    text-transform: uppercase; letter-spacing: 0.08em;
    color: {MID}; margin-bottom: 4px;
}}
.kpi-value {{
    font-size: 2rem; font-weight: 800; line-height: 1;
    margin-bottom: 6px;
}}
.kpi-value.teal   {{ color: {TEAL}; }}
.kpi-value.orange {{ color: {ORANGE}; }}
.kpi-value.success{{ color: {SUCCESS}; }}
.kpi-value.danger {{ color: {DANGER}; }}
.kpi-value.warning{{ color: {WARNING_COL}; }}
.kpi-sub {{
    font-size: 0.76rem; color: {MID};
}}

/* ── SECTION CARDS ── */
.section-card {{
    background: white; border: 1px solid #E2E8F0;
    border-radius: 14px; padding: 22px 24px;
    box-shadow: 0 2px 8px rgba(0,0,0,0.04);
    margin-bottom: 20px;
}}
.section-title {{
    font-size: 1rem; font-weight: 700; color: {DARK};
    margin-bottom: 4px; display: flex; align-items: center; gap: 8px;
}}
.section-subtitle {{
    font-size: 0.78rem; color: {MID}; margin-bottom: 16px;
}}

/* ── SEMÁFORO TABLE ── */
.semaforo-table {{ width: 100%; border-collapse: collapse; }}
.semaforo-table th {{
    background: {TEAL_LIGHT}; color: {TEAL_DARK};
    font-size: 0.72rem; font-weight: 700;
    text-transform: uppercase; letter-spacing: 0.06em;
    padding: 10px 14px; text-align: left;
}}
.semaforo-table td {{
    padding: 10px 14px;
    font-size: 0.84rem; color: {DARK};
    border-bottom: 1px solid #F1F5F9;
}}
.semaforo-table tr:hover td {{ background: #F8FAFD; }}
.badge-cumplido   {{ background:#DCFCE7; color:#15803D; padding:3px 10px; border-radius:999px; font-size:0.72rem; font-weight:700; }}
.badge-riesgo     {{ background:#FEF3C7; color:#92400E; padding:3px 10px; border-radius:999px; font-size:0.72rem; font-weight:700; }}
.badge-incumplido {{ background:#FEE2E2; color:#991B1B; padding:3px 10px; border-radius:999px; font-size:0.72rem; font-weight:700; }}

/* ── INSIGHT BOX ── */
.insight-box {{
    background: linear-gradient(135deg, {TEAL_LIGHT}, #FFFBF5);
    border: 1px solid {TEAL_MID}40;
    border-left: 4px solid {TEAL};
    border-radius: 12px;
    padding: 18px 22px;
    margin-top: 16px;
}}
.insight-box .insight-title {{
    font-size: 0.72rem; font-weight: 700;
    text-transform: uppercase; letter-spacing: 0.08em;
    color: {TEAL_DARK}; margin-bottom: 8px;
}}
.insight-box .insight-body {{
    font-size: 0.87rem; color: {DARK}; line-height: 1.75;
}}

/* ── MODEL BOX ── */
.model-box {{
    background: linear-gradient(135deg, {ORANGE_LIGHT}, #FFF8F5);
    border: 1px solid {ORANGE}40;
    border-left: 4px solid {ORANGE};
    border-radius: 12px;
    padding: 18px 22px;
    margin: 16px 0;
}}
.model-box .model-title {{
    font-size: 0.72rem; font-weight: 700;
    text-transform: uppercase; letter-spacing: 0.08em;
    color: {ORANGE_DARK}; margin-bottom: 8px;
}}

/* ── TAB NAV ── */
[data-baseweb="tab-list"] {{
    background: {TEAL_LIGHT} !important;
    border-radius: 12px !important;
    padding: 4px !important;
    gap: 4px !important;
}}
[data-baseweb="tab"] {{
    border-radius: 10px !important;
    font-weight: 600 !important;
    font-size: 0.84rem !important;
    color: {TEAL_DARK} !important;
}}
[aria-selected="true"][data-baseweb="tab"] {{
    background: {TEAL} !important;
    color: white !important;
}}

/* ── SIDEBAR ── */
[data-testid="stSidebar"] {{
    background: white !important;
    border-right: 1px solid #E2E8F0 !important;
}}
[data-testid="stSidebar"] .stSelectbox label,
[data-testid="stSidebar"] .stMultiSelect label {{
    font-size: 0.74rem !important; font-weight: 700 !important;
    color: {MID} !important; text-transform: uppercase !important;
    letter-spacing: 0.06em !important;
}}

/* ── SLIDER ── */
[data-testid="stSlider"] .stSlider > div > div > div {{
    background: {TEAL} !important;
}}
.stSlider > div > div > div > div {{ background: {TEAL} !important; }}

/* ── METRIC ── */
[data-testid="stMetric"] {{
    background: white;
    border: 1px solid #E2E8F0;
    border-radius: 12px;
    padding: 14px 18px;
}}
[data-testid="stMetricValue"] {{
    font-family: 'Poppins', sans-serif !important;
    font-weight: 800 !important;
    color: {TEAL} !important;
}}

/* ── FOOTER ── */
.pl-footer {{
    text-align: center;
    padding: 24px;
    color: {MID};
    font-size: 0.82rem;
    border-top: 1px solid #E2E8F0;
    margin-top: 32px;
    line-height: 1.8;
}}
.pl-footer strong {{ color: {TEAL}; }}
</style>
""", unsafe_allow_html=True)


# ─────────────────────────────────────────────
# HELPERS
# ─────────────────────────────────────────────
def cop_fmt(n: float) -> str:
    """Formatea un número como COP (ej: $18.45 M)."""
    if abs(n) >= 1_000_000_000:
        return f"${n/1_000_000_000:.2f} B"
    elif abs(n) >= 1_000_000:
        return f"${n/1_000_000:.2f} M"
    else:
        return f"${n:,.0f}"

def hex_to_rgba(hex_code, alpha=1.0):
    """Convierte hex a rgba para Plotly."""
    hex_code = hex_code.lstrip('#')
    rgb = tuple(int(hex_code[i:i+2], 16) for i in (0, 2, 4))
    return f"rgba({rgb[0]}, {rgb[1]}, {rgb[2]}, {alpha})"

def semaforo_badge(estado: str) -> str:
    classes = {
        "Cumplido":   "badge-cumplido",
        "En Riesgo":  "badge-riesgo",
        "Incumplido": "badge-incumplido",
    }
    icons = {"Cumplido": "✅", "En Riesgo": "⚠️", "Incumplido": "🔴"}
    cls = classes.get(estado, "badge-riesgo")
    icon = icons.get(estado, "")
    return f'<span class="{cls}">{icon} {estado}</span>'

def plotly_defaults(fig, height=380):
    fig.update_layout(
        plot_bgcolor=WHITE,
        paper_bgcolor=WHITE,
        font=dict(family="Poppins, sans-serif", color=DARK),
        margin=dict(l=10, r=10, t=30, b=10),
        height=height,
        legend=dict(
            orientation="h", y=1.1, x=0,
            font=dict(size=10, color=MID),
            bgcolor="rgba(0,0,0,0)"
        ),
    )
    fig.update_xaxes(showgrid=False, zeroline=False, linecolor="#E2E8F0",
                     tickfont=dict(size=10, color=MID))
    fig.update_yaxes(showgrid=True, gridcolor="#F1F5F9", zeroline=False,
                     tickfont=dict(size=10, color=MID))
    return fig


# ─────────────────────────────────────────────
# CARGA DE DATOS
# ─────────────────────────────────────────────
DATA_DIR = os.path.join(os.path.dirname(__file__), "data")

@st.cache_data
def load_data():
    vendedores    = pd.read_csv(os.path.join(DATA_DIR, "vendedores.csv"))
    clientes      = pd.read_csv(os.path.join(DATA_DIR, "clientes.csv"))
    transacciones = pd.read_csv(os.path.join(DATA_DIR, "transacciones.csv"))
    metas         = pd.read_csv(os.path.join(DATA_DIR, "metas.csv"))

    # Join enriquecido
    trx = transacciones.merge(
        vendedores[["cod_vendedor", "nombre", "regional", "linea_asignada"]],
        on="cod_vendedor", how="left"
    ).merge(
        clientes[["cod_cliente", "razon_social", "ciudad", "canal"]],
        on="cod_cliente", how="left"
    )
    return vendedores, clientes, trx, metas

vendedores, clientes, trx, metas = load_data()

# ─────────────────────────────────────────────
# SIDEBAR FILTROS
# ─────────────────────────────────────────────
with st.sidebar:
    st.markdown(f"""
<div style="padding: 8px 0 20px 0; border-bottom: 1px solid #E2E8F0; margin-bottom: 20px;">
<div style="font-size:1.1rem; font-weight:800; color:{TEAL};">💊 PharmaLife</div>
<div style="font-size:0.72rem; color:{MID}; font-weight:500;">Sales Intelligence · Q1 2026</div>
</div>
    """, unsafe_allow_html=True)

    st.markdown(f'<p style="font-size:0.7rem;font-weight:700;text-transform:uppercase;letter-spacing:.08em;color:{MID};">Filtros Globales</p>', unsafe_allow_html=True)

    periodos_opt = ["Todos"] + sorted(trx["periodo"].unique().tolist())
    sel_periodo = st.selectbox("📅 Período", periodos_opt, index=0)

    regionales_opt = ["Todas"] + sorted(trx["regional"].unique().tolist())
    sel_regional = st.selectbox("🗺️ Regional", regionales_opt, index=0)

    canales_opt = ["Todos"] + sorted(trx["canal"].unique().tolist())
    sel_canal = st.selectbox("🏪 Canal", canales_opt, index=0)

    lineas_opt = ["Todas"] + sorted(trx["linea"].unique().tolist())
    sel_linea = st.selectbox("💊 Línea", lineas_opt, index=0)

    semaforos_opt = ["Todos", "Cumplido", "En Riesgo", "Incumplido"]
    sel_semaforo = st.selectbox("🚦 Semáforo", semaforos_opt, index=0)

    st.markdown("---")
    st.markdown(f'<p style="font-size:0.7rem;font-weight:700;text-transform:uppercase;letter-spacing:.08em;color:{MID};">Leyenda</p>', unsafe_allow_html=True)
    st.markdown(f"""
<div style="font-size:0.78rem; line-height:2;">
<span style="color:{SUCCESS};font-weight:700;">●</span> Cumplido ≥ 100%<br>
<span style="color:{WARNING_COL};font-weight:700;">●</span> En Riesgo 85–99%<br>
<span style="color:{DANGER};font-weight:700;">●</span> Incumplido &lt; 85%
</div>
    """, unsafe_allow_html=True)

    st.markdown("---")
    st.markdown(f"""
<div style="font-size:0.72rem; color:{MID}; line-height:1.6;">
<strong style="color:{TEAL};">Eunoia Consulting</strong><br>
        Analista: Fayder Arroyo Herazo<br>
        Abril 2026 · Bogotá–Cartagena
</div>
    """, unsafe_allow_html=True)

# ─────────────────────────────────────────────
# APLICAR FILTROS
# ─────────────────────────────────────────────
df = trx.copy()
if sel_periodo   != "Todos": df = df[df["periodo"] == sel_periodo]
if sel_regional  != "Todas": df = df[df["regional"] == sel_regional]
if sel_canal     != "Todos": df = df[df["canal"] == sel_canal]
if sel_linea     != "Todas": df = df[df["linea"] == sel_linea]
if sel_semaforo  != "Todos": df = df[df["semaforo"] == sel_semaforo]

# ─────────────────────────────────────────────
# HEADER PRINCIPAL
# ─────────────────────────────────────────────
st.markdown(f"""
<div class="pl-header">
<div class="pl-header-left">
<h1>💊 Laboratorios PharmaLife S.A.S.</h1>
<p>Sales Intelligence Dashboard · Análisis de Ventas Q1 2026 · NIT 830.412.765-1</p>
</div>
<div class="pl-header-right">
<div class="pl-badge">🏢 Eunoia Consulting · Proceso de Selección</div><br>
<span class="pl-date">Analista BI: Fayder Arroyo Herazo · Abril 2026</span>
</div>
</div>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────
# TABS DE NAVEGACIÓN
# ─────────────────────────────────────────────
tab1, tab2, tab3, tab4 = st.tabs([
    "📊 Resumen Ejecutivo",
    "🏆 Ranking de Vendedores",
    "🏢 Análisis por Cliente",
    "🔮 Proyecciones & Modelos",
])


# ══════════════════════════════════════════════
# PÁGINA 1 — RESUMEN EJECUTIVO
# ══════════════════════════════════════════════
with tab1:

    total_ventas    = df["ventas_real_cop"].sum()
    total_meta      = df["meta_cop"].sum()
    cumplimiento_g  = (total_ventas / total_meta * 100) if total_meta > 0 else 0
    brecha_total    = total_ventas - total_meta
    n_cumplidos     = len(df[df["semaforo"] == "Cumplido"])
    n_riesgo        = len(df[df["semaforo"] == "En Riesgo"])
    n_incumplidos   = len(df[df["semaforo"] == "Incumplido"])
    n_tx            = len(df)

    # ── KPIs ──
    st.markdown(f"""
<div class="kpi-grid">
<div class="kpi-card teal">
<div class="kpi-icon">💰</div>
<div class="kpi-label">Facturación Total Q1</div>
<div class="kpi-value teal">{cop_fmt(total_ventas)}</div>
<div class="kpi-sub">Meta: {cop_fmt(total_meta)}</div>
</div>
<div class="kpi-card {'success' if cumplimiento_g >= 100 else 'warning' if cumplimiento_g >= 85 else 'danger'}">
<div class="kpi-icon">🎯</div>
<div class="kpi-label">Cumplimiento Global</div>
<div class="kpi-value {'success' if cumplimiento_g >= 100 else 'warning' if cumplimiento_g >= 85 else 'danger'}">{cumplimiento_g:.1f}%</div>
<div class="kpi-sub">{'✅ Meta alcanzada' if cumplimiento_g >= 100 else '⚠️ En riesgo' if cumplimiento_g >= 85 else '🔴 Incumplido'}</div>
</div>
<div class="kpi-card {'success' if brecha_total >= 0 else 'danger'}">
<div class="kpi-icon">{'📈' if brecha_total >= 0 else '📉'}</div>
<div class="kpi-label">Superávit / Déficit</div>
<div class="kpi-value {'success' if brecha_total >= 0 else 'danger'}">{'+' if brecha_total >= 0 else ''}{cop_fmt(brecha_total)}</div>
<div class="kpi-sub">vs Meta asignada Q1</div>
</div>
<div class="kpi-card orange">
<div class="kpi-icon">👥</div>
<div class="kpi-label">Vendedores Activos</div>
<div class="kpi-value orange">{df['cod_vendedor'].nunique()}</div>
<div class="kpi-sub">{n_cumplidos} cumplidos · {n_riesgo} riesgo · {n_incumplidos} incumplidos</div>
</div>
</div>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns([5, 4], gap="large")

    # ── GAUGE de Cumplimiento ──
    with col1:
        gauge_color = TEAL if cumplimiento_g >= 100 else WARNING_COL if cumplimiento_g >= 85 else DANGER

        fig_gauge = go.Figure(go.Indicator(
            mode="gauge+number+delta",
            value=cumplimiento_g,
            number=dict(suffix="%", font=dict(size=52, family="Poppins", color=DARK)),
            delta=dict(reference=100, relative=False,
                       increasing=dict(color=SUCCESS),
                       decreasing=dict(color=DANGER),
                       font=dict(size=18)),
            gauge=dict(
                axis=dict(range=[0, 130], tickfont=dict(size=11, color=MID),
                          tickvals=[0, 25, 50, 75, 85, 100, 115, 130],
                          ticktext=["0%","25%","50%","75%","85%","100%","115%","130%"]),
                bar=dict(color=gauge_color, thickness=0.28),
                bgcolor=WHITE,
                borderwidth=0,
                steps=[
                    dict(range=[0, 85],   color="#FEE2E2"),
                    dict(range=[85, 100], color="#FEF3C7"),
                    dict(range=[100, 130],color="#DCFCE7"),
                ],
                threshold=dict(line=dict(color=TEAL, width=3), thickness=0.85, value=100),
            ),
            title=dict(text="Cumplimiento Global Q1 2026", font=dict(size=14, color=MID, family="Poppins")),
        ))
        fig_gauge.update_layout(
            paper_bgcolor=WHITE, height=320,
            margin=dict(l=20, r=20, t=40, b=10),
            font=dict(family="Poppins")
        )
        st.markdown('<div class="section-card">', unsafe_allow_html=True)
        st.plotly_chart(fig_gauge, use_container_width=True, config={"displayModeBar": False})
        st.markdown('</div>', unsafe_allow_html=True)

    # ── Distribución por Semáforo & Regional ──
    with col2:
        # Semáforo Donut
        sema_counts = df.groupby("semaforo").size().reset_index(name="n")
        fig_donut = go.Figure(go.Pie(
            labels=sema_counts["semaforo"],
            values=sema_counts["n"],
            hole=0.62,
            marker=dict(colors=[SEMAFORO_COLORS.get(s, MID) for s in sema_counts["semaforo"]]),
            textinfo="label+percent",
            textfont=dict(size=11, family="Poppins"),
            hovertemplate="<b>%{label}</b><br>%{value} transacciones<br>%{percent}<extra></extra>",
        ))
        fig_donut.add_annotation(
            text=f"<b>{n_tx}</b><br><span style='font-size:10px'>Pedidos</span>",
            x=0.5, y=0.5, showarrow=False,
            font=dict(size=20, color=DARK, family="Poppins"),
        )
        plotly_defaults(fig_donut, height=280)
        fig_donut.update_layout(showlegend=True,
                                legend=dict(orientation="h", y=-0.05, x=0.5, xanchor="center"))

        # Ventas por Regional (barras)
        reg_df = df.groupby("regional").agg(
            ventas=("ventas_real_cop", "sum"),
            meta=("meta_cop", "sum")
        ).reset_index()
        reg_df["cumpl"] = reg_df["ventas"] / reg_df["meta"] * 100

        fig_reg = go.Figure()
        fig_reg.add_trace(go.Bar(
            x=reg_df["regional"], y=reg_df["meta"] / 1e6,
            name="Meta", marker_color="rgba(0, 139, 125, 0.3)",
            marker_line_color=TEAL, marker_line_width=1.5,
        ))
        fig_reg.add_trace(go.Bar(
            x=reg_df["regional"], y=reg_df["ventas"] / 1e6,
            name="Ventas Real", marker_color=TEAL,
        ))
        fig_reg.update_layout(barmode="overlay", height=260)
        plotly_defaults(fig_reg, height=260)
        fig_reg.update_yaxes(ticksuffix=" M")

        st.markdown('<div class="section-card">', unsafe_allow_html=True)
        st.markdown('<div class="section-title">🚦 Distribución por Semáforo</div>', unsafe_allow_html=True)
        st.plotly_chart(fig_donut, use_container_width=True, config={"displayModeBar": False})
        st.markdown('</div>', unsafe_allow_html=True)

        st.markdown('<div class="section-card">', unsafe_allow_html=True)
        st.markdown('<div class="section-title">🗺️ Ventas por Regional</div>', unsafe_allow_html=True)
        st.plotly_chart(fig_reg, use_container_width=True, config={"displayModeBar": False})
        st.markdown('</div>', unsafe_allow_html=True)

    # ── Tabla Semáforo por Período ──
    st.markdown('<div class="section-card">', unsafe_allow_html=True)
    st.markdown('<div class="section-title">📅 Estado Mensual Q1 2026</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-subtitle">Cumplimiento por período con indicadores de alerta</div>', unsafe_allow_html=True)

    monthly = trx.groupby("periodo").agg(
        ventas_real=("ventas_real_cop", "sum"),
        meta=("meta_cop", "sum"),
        vendedores_ok=("semaforo", lambda x: (x == "Cumplido").sum()),
        top=("nombre", lambda x: x.value_counts().index[0] if len(x) > 0 else "-")
    ).reset_index()
    monthly["cumpl_pct"] = monthly["ventas_real"] / monthly["meta"] * 100
    monthly["brecha"]    = monthly["ventas_real"] - monthly["meta"]
    monthly["semaforo"]  = monthly["cumpl_pct"].apply(
        lambda x: "Cumplido" if x >= 100 else "En Riesgo" if x >= 85 else "Incumplido"
    )

    periodo_order = {"Ene-26": 0, "Feb-26": 1, "Mar-26": 2}
    monthly["_order"] = monthly["periodo"].map(periodo_order).fillna(99)
    monthly = monthly.sort_values("_order").drop("_order", axis=1)

    rows_html = ""
    for _, row in monthly.iterrows():
        brecha_str = f"+{cop_fmt(row['brecha'])}" if row['brecha'] >= 0 else cop_fmt(row['brecha'])
        badge = semaforo_badge(row["semaforo"])
        rows_html += f"""
<tr>
<td><strong>{row['periodo']}</strong></td>
<td>{cop_fmt(row['ventas_real'])}</td>
<td>{cop_fmt(row['meta'])}</td>
<td><strong>{row['cumpl_pct']:.1f}%</strong></td>
<td style="color:{'#15803D' if row['brecha']>=0 else '#991B1B'}; font-weight:600">{brecha_str}</td>
<td>{row['vendedores_ok']} / {row['vendedores_ok'] + (monthly['vendedores_ok'].max() - row['vendedores_ok'])}</td>
<td>{badge}</td>
</tr>
        """

    st.markdown(f"""
<table class="semaforo-table">
<thead>
<tr>
<th>Período</th><th>Venta Real COP</th><th>Meta COP</th>
<th>Cumpl. %</th><th>Superávit/Déficit</th><th>Vendedores OK</th><th>Estado</th>
</tr>
</thead>
<tbody>{rows_html}</tbody>
</table>
    """, unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

    # ── Insight Ejecutivo ──
    mejor_mes = monthly.loc[monthly["cumpl_pct"].idxmax(), "periodo"]
    peor_mes  = monthly.loc[monthly["cumpl_pct"].idxmin(), "periodo"]
    mejor_regional = reg_df.loc[reg_df["cumpl"].idxmax(), "regional"]
    st.markdown(f"""
<div class="insight-box">
<div class="insight-title">💡 Hallazgo Ejecutivo · Q1 2026</div>
<div class="insight-body">
            La compañía cerró Q1 2026 con una facturación de <strong>{cop_fmt(total_ventas)}</strong> sobre una meta de
<strong>{cop_fmt(total_meta)}</strong>, logrando un cumplimiento global del <strong>{cumplimiento_g:.1f}%</strong>
            {'con superávit de ' + cop_fmt(brecha_total) if brecha_total >= 0 else 'con déficit de ' + cop_fmt(abs(brecha_total))}.
<strong>{mejor_mes}</strong> fue el mes de mayor desempeño y la <strong>Regional {mejor_regional}</strong> lideró
            en aporte proporcional. De {df['cod_vendedor'].nunique()} vendedores activos, <strong>{n_cumplidos} cumplieron</strong>
            la meta en los períodos analizados. Las regionales Pacífica y Llanos requieren plan de acción inmediato.
</div>
</div>
    """, unsafe_allow_html=True)


# ══════════════════════════════════════════════
# PÁGINA 2 — RANKING DE VENDEDORES
# ══════════════════════════════════════════════
with tab2:

    # Resumen por vendedor
    v_df = df.groupby(["cod_vendedor", "nombre", "regional", "linea_asignada"]).agg(
        ventas=("ventas_real_cop", "sum"),
        meta=("meta_cop", "sum"),
        pedidos=("id_tx", "count"),
        cumplidos=("semaforo", lambda x: (x == "Cumplido").sum()),
    ).reset_index()
    v_df["cumpl_pct"] = v_df["ventas"] / v_df["meta"] * 100
    v_df["brecha"]    = v_df["ventas"] - v_df["meta"]
    v_df["semaforo"]  = v_df["cumpl_pct"].apply(
        lambda x: "Cumplido" if x >= 100 else "En Riesgo" if x >= 85 else "Incumplido"
    )
    v_df = v_df.sort_values("cumpl_pct", ascending=False).reset_index(drop=True)

    # ── KPIs vendedores ──
    top_vendedor = v_df.iloc[0]
    bottom_vendedor = v_df.iloc[-1]
    avg_cumpl = v_df["cumpl_pct"].mean()

    col_k1, col_k2, col_k3, col_k4 = st.columns(4)
    with col_k1:
        st.markdown(f"""
<div class="kpi-card teal" style="border-radius:14px;padding:18px;border-top:4px solid {TEAL};">
<div class="kpi-icon">🥇</div>
<div class="kpi-label">Top Vendedor Q1</div>
<div class="kpi-value teal" style="font-size:1.3rem;">{top_vendedor['nombre'].split()[0]}</div>
<div class="kpi-sub">{cop_fmt(top_vendedor['ventas'])} · {top_vendedor['cumpl_pct']:.0f}%</div>
</div>
        """, unsafe_allow_html=True)
    with col_k2:
        st.markdown(f"""
<div class="kpi-card danger" style="border-radius:14px;padding:18px;border-top:4px solid {DANGER};">
<div class="kpi-icon">⚠️</div>
<div class="kpi-label">Menor Performance</div>
<div class="kpi-value danger" style="font-size:1.3rem;">{bottom_vendedor['nombre'].split()[0]}</div>
<div class="kpi-sub">{cop_fmt(bottom_vendedor['ventas'])} · {bottom_vendedor['cumpl_pct']:.0f}%</div>
</div>
        """, unsafe_allow_html=True)
    with col_k3:
        st.markdown(f"""
<div class="kpi-card warning" style="border-radius:14px;padding:18px;border-top:4px solid {WARNING_COL};">
<div class="kpi-icon">📊</div>
<div class="kpi-label">Cumplimiento Promedio</div>
<div class="kpi-value warning" style="font-size:1.9rem;">{avg_cumpl:.1f}%</div>
<div class="kpi-sub">Promedio del equipo comercial</div>
</div>
        """, unsafe_allow_html=True)
    with col_k4:
        ratio_exito = len(v_df[v_df["cumpl_pct"] >= 100]) / len(v_df) * 100
        st.markdown(f"""
<div class="kpi-card orange" style="border-radius:14px;padding:18px;border-top:4px solid {ORANGE};">
<div class="kpi-icon">🎯</div>
<div class="kpi-label">Ratio de Éxito</div>
<div class="kpi-value orange" style="font-size:1.9rem;">{ratio_exito:.0f}%</div>
<div class="kpi-sub">{len(v_df[v_df['cumpl_pct']>=100])} de {len(v_df)} vendedores</div>
</div>
        """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    col_a, col_b = st.columns([6, 4], gap="large")

    # ── Barras Horizontales – Ranking ──
    with col_a:
        v_sorted = v_df.sort_values("cumpl_pct")
        bar_colors = [
            SUCCESS if x >= 100 else WARNING_COL if x >= 85 else DANGER
            for x in v_sorted["cumpl_pct"]
        ]

        fig_rank = go.Figure()
        fig_rank.add_trace(go.Bar(
            y=v_sorted["nombre"],
            x=v_sorted["meta"] / 1e6,
            orientation="h",
            name="Meta",
            marker_color="#E2E8F0",
            marker_line_width=0,
            width=0.5,
        ))
        fig_rank.add_trace(go.Bar(
            y=v_sorted["nombre"],
            x=v_sorted["ventas"] / 1e6,
            orientation="h",
            name="Ventas Real",
            marker_color=bar_colors,
            marker_line_width=0,
            width=0.5,
            text=[f"{c:.0f}%" for c in v_sorted["cumpl_pct"]],
            textposition="outside",
            textfont=dict(size=11, color=DARK, family="Poppins"),
        ))
        fig_rank.add_vline(x=0, line_color="#E2E8F0", line_width=1)

        plotly_defaults(fig_rank, height=420)
        fig_rank.update_layout(
            barmode="overlay",
            title=dict(text="🏆 Ranking de Vendedores · Cumplimiento Q1 2026",
                       font=dict(size=13, color=DARK), x=0.0),
            xaxis=dict(title="COP (Millones)", ticksuffix=" M"),
            legend=dict(orientation="h", y=1.08, x=0),
        )

        st.markdown('<div class="section-card">', unsafe_allow_html=True)
        st.plotly_chart(fig_rank, use_container_width=True, config={"displayModeBar": False})
        st.markdown('</div>', unsafe_allow_html=True)

    # ── Radar Chart por Vendedor ──
    with col_b:
        try:
            # Normalizar métricas para radar
            radar_metrics = ["Ventas", "Cumpl%", "Pedidos", "Brecha+"]
            fig_radar = go.Figure()
            colors_radar = [TEAL, ORANGE, SUCCESS, WARNING_COL, DANGER, "#8B5CF6", "#EC4899", "#06B6D4"]

            v_radar = v_df.copy()
            v_radar["brecha_pos"] = v_radar["brecha"].clip(lower=0)

            def normalize(s):
                mn, mx = s.min(), s.max()
                if mx - mn < 1e-6: return s * 0 + 50
                return ((s - mn) / (mx - mn + 1e-9) * 100).round(1)

            v_radar["r_ventas"]  = normalize(v_radar["ventas"])
            v_radar["r_cumpl"]   = normalize(v_radar["cumpl_pct"])
            v_radar["r_pedidos"] = normalize(v_radar["pedidos"])
            v_radar["r_brecha"]  = normalize(v_radar["brecha_pos"])

            for i, (_, row) in enumerate(v_radar.iterrows()):
                c_hex = colors_radar[i % len(colors_radar)]
                fig_radar.add_trace(go.Scatterpolar(
                    r=[row["r_ventas"], row["r_cumpl"], row["r_pedidos"], row["r_brecha"], row["r_ventas"]],
                    theta=["Ventas", "Cumpl%", "Pedidos", "Brecha+", "Ventas"],
                    name=row["nombre"].split()[0],
                    line=dict(color=c_hex, width=2),
                    fill="toself",
                    fillcolor=hex_to_rgba(c_hex, 0.15),
                    opacity=0.85,
                ))

            fig_radar.update_layout(
                polar=dict(
                    radialaxis=dict(visible=True, range=[0, 100],
                                    tickfont=dict(size=9, color=MID)),
                    angularaxis=dict(tickfont=dict(size=11, color=DARK)),
                    bgcolor=WHITE,
                ),
                showlegend=True,
                paper_bgcolor=WHITE,
                plot_bgcolor=WHITE,
                height=400,
                margin=dict(l=30, r=30, t=50, b=30),
                title=dict(text="🕷️ Perfil Multicriterio · Vendedores",
                           font=dict(size=13, color=DARK), x=0.0),
                font=dict(family="Poppins"),
                legend=dict(orientation="v", x=1.0, y=1.0, font=dict(size=9)),
            )

            st.markdown('<div class="section-card">', unsafe_allow_html=True)
            st.plotly_chart(fig_radar, use_container_width=True, config={"displayModeBar": False})
            st.markdown('</div>', unsafe_allow_html=True)
        except Exception as e:
            st.error(f"Error cargando Radar Chart: {e}")
            st.info("💡 Tip: Intenta refrescar el navegador (F5).")

    # ── Tabla detallada semáforo ──
    st.markdown('<div class="section-card">', unsafe_allow_html=True)
    st.markdown('<div class="section-title">📋 Detalle Completo por Vendedor</div>', unsafe_allow_html=True)

    rows_v = ""
    for i, row in v_df.iterrows():
        badge = semaforo_badge(row["semaforo"])
        brecha_str = f"+{cop_fmt(row['brecha'])}" if row["brecha"] >= 0 else cop_fmt(row["brecha"])
        medal = "🥇" if i == 0 else "🥈" if i == 1 else "🥉" if i == 2 else "  "
        rows_v += f"""
<tr>
<td>{medal} <strong>{row['nombre']}</strong></td>
<td>{row['regional']}</td>
<td><span style='font-size:0.75rem;color:{MID};'>{row['linea_asignada']}</span></td>
<td style='font-weight:700;color:{TEAL};'>{cop_fmt(row['ventas'])}</td>
<td style='color:{MID};'>{cop_fmt(row['meta'])}</td>
<td style='font-weight:700;color:{"#15803D" if row["brecha"]>=0 else "#991B1B"};'>{brecha_str}</td>
<td style='font-weight:800;font-size:1.1rem;color:{"#15803D" if row["cumpl_pct"]>=100 else "#92400E" if row["cumpl_pct"]>=85 else "#991B1B"};'>{row['cumpl_pct']:.1f}%</td>
<td>{badge}</td>
</tr>
        """
    st.markdown(f"""
<table class="semaforo-table">
<thead>
<tr><th>Vendedor</th><th>Regional</th><th>Línea</th><th>Ventas Real</th>
<th>Meta</th><th>Brecha</th><th>Cumpl.%</th><th>Estado</th></tr>
</thead>
<tbody>{rows_v}</tbody>
</table>
    """, unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)


# ══════════════════════════════════════════════
# PÁGINA 3 — ANÁLISIS POR CLIENTE
# ══════════════════════════════════════════════
with tab3:

    # Resumen por cliente
    c_df = df.groupby(["cod_cliente", "razon_social", "ciudad", "canal"]).agg(
        ventas=("ventas_real_cop", "sum"),
        meta=("meta_cop", "sum"),
        pedidos=("id_tx", "count"),
    ).reset_index()
    c_df["cumpl_pct"] = c_df["ventas"] / c_df["meta"] * 100
    c_df["brecha"]    = c_df["ventas"] - c_df["meta"]
    c_df["semaforo"]  = c_df["cumpl_pct"].apply(
        lambda x: "Cumplido" if x >= 100 else "En Riesgo" if x >= 85 else "Incumplido"
    )
    c_df = c_df.sort_values("ventas", ascending=False).reset_index(drop=True)

    col_c1, col_c2 = st.columns([5, 5], gap="large")

    with col_c1:
        # ── TREEMAP por cliente ──
        CANAL_COLORS = {
            "Institucional":      TEAL,
            "Cadena Farmacéutica": ORANGE,
            "Canal Independiente": "#8B5CF6",
            "Distribuidor":        WARNING_COL,
        }
        tree_colors = [CANAL_COLORS.get(c, MID) for c in c_df["canal"]]

        fig_tree = px.treemap(
            c_df,
            path=["canal", "razon_social"],
            values="ventas",
            color="cumpl_pct",
            color_continuous_scale=[[0, "#FEE2E2"], [0.85, "#FEF3C7"], [1, "#DCFCE7"]],
            color_continuous_midpoint=100,
            hover_data={"ventas": True, "cumpl_pct": ":.1f", "brecha": True},
            custom_data=["razon_social", "ventas", "cumpl_pct", "brecha"],
        )
        fig_tree.update_traces(
            textfont=dict(family="Poppins", size=12),
            hovertemplate="<b>%{customdata[0]}</b><br>Ventas: COP %{customdata[1]:,.0f}<br>Cumpl: %{customdata[2]:.1f}%<extra></extra>",
        )
        plotly_defaults(fig_tree, height=400)
        fig_tree.update_layout(
            title=dict(text="🗂️ Top Clientes · Treemap por Canal", font=dict(size=13, color=DARK)),
            coloraxis_colorbar=dict(title="Cumpl%", tickfont=dict(size=9)),
            margin=dict(l=10, r=10, t=40, b=10),
        )

        st.markdown('<div class="section-card">', unsafe_allow_html=True)
        st.plotly_chart(fig_tree, use_container_width=True, config={"displayModeBar": False})
        st.markdown('</div>', unsafe_allow_html=True)

    with col_c2:
        # ── Scatter: Ventas vs Meta ──
        fig_scatter = go.Figure()
        canal_list = c_df["canal"].unique()
        scatter_colors = [TEAL, ORANGE, "#8B5CF6", WARNING_COL]
        for i, canal in enumerate(canal_list):
            sub = c_df[c_df["canal"] == canal]
            fig_scatter.add_trace(go.Scatter(
                x=sub["meta"] / 1e6,
                y=sub["ventas"] / 1e6,
                mode="markers+text",
                name=canal,
                marker=dict(
                    size=[abs(b) / 500_000 + 14 for b in sub["brecha"]],
                    color=scatter_colors[i % len(scatter_colors)],
                    opacity=0.85,
                    line=dict(color=WHITE, width=2),
                ),
                text=sub["razon_social"].apply(lambda x: x.split()[0]),
                textposition="top center",
                textfont=dict(size=9, color=DARK),
                hovertemplate="<b>%{text}</b><br>Meta: $%{x:.1f}M<br>Ventas: $%{y:.1f}M<extra></extra>"
            ))

        # Línea de paridad (Meta = Ventas)
        mx = c_df[["ventas", "meta"]].max().max() / 1e6 * 1.1
        fig_scatter.add_shape(type="line", x0=0, y0=0, x1=mx, y1=mx,
                              line=dict(color=TEAL, dash="dash", width=1.5))
        fig_scatter.add_annotation(x=mx * 0.7, y=mx * 0.73,
                                   text="Paridad (Cumpl. 100%)",
                                   font=dict(size=9, color=TEAL), showarrow=False)

        plotly_defaults(fig_scatter, height=400)
        fig_scatter.update_layout(
            title=dict(text="🎯 Ventas Real vs Meta · Clientes", font=dict(size=13, color=DARK)),
            xaxis=dict(title="Meta COP (M)", ticksuffix=" M"),
            yaxis=dict(title="Ventas Real COP (M)", ticksuffix=" M"),
        )

        st.markdown('<div class="section-card">', unsafe_allow_html=True)
        st.plotly_chart(fig_scatter, use_container_width=True, config={"displayModeBar": False})
        st.markdown('</div>', unsafe_allow_html=True)

    # ── Donut por Canal + Tabla Clientes ──
    col_d1, col_d2 = st.columns([4, 6], gap="large")

    with col_d1:
        canal_df = df.groupby("canal")["ventas_real_cop"].sum().reset_index()
        canal_df["pct"] = canal_df["ventas_real_cop"] / canal_df["ventas_real_cop"].sum() * 100
        fig_canal_donut = go.Figure(go.Pie(
            labels=canal_df["canal"],
            values=canal_df["ventas_real_cop"],
            hole=0.58,
            marker=dict(colors=[TEAL, ORANGE, "#8B5CF6", WARNING_COL]),
            textinfo="label+percent",
            textfont=dict(size=10, family="Poppins"),
            hovertemplate="<b>%{label}</b><br>%{value:,.0f} COP<br>%{percent}<extra></extra>",
        ))
        fig_canal_donut.add_annotation(
            text=f"<b>4</b><br>Canales",
            x=0.5, y=0.5, showarrow=False,
            font=dict(size=18, color=DARK, family="Poppins"),
        )
        plotly_defaults(fig_canal_donut, height=310)
        fig_canal_donut.update_layout(showlegend=True,
            legend=dict(orientation="h", y=-0.05, x=0.5, xanchor="center"),
            title=dict(text="🏪 Mix de Canal", font=dict(size=13, color=DARK)))

        st.markdown('<div class="section-card">', unsafe_allow_html=True)
        st.plotly_chart(fig_canal_donut, use_container_width=True, config={"displayModeBar": False})
        st.markdown('</div>', unsafe_allow_html=True)

    with col_d2:
        st.markdown('<div class="section-card">', unsafe_allow_html=True)
        st.markdown('<div class="section-title">🏢 Top Clientes · Detalle Q1</div>', unsafe_allow_html=True)

        rows_c = ""
        for i, row in c_df.iterrows():
            badge = semaforo_badge(row["semaforo"])
            brecha_str = (f"+{cop_fmt(row['brecha'])}" if row["brecha"] >= 0
                          else cop_fmt(row["brecha"]))
            medal = "🥇" if i == 0 else "🥈" if i == 1 else "🥉" if i == 2 else f"#{i+1}"
            rows_c += f"""
<tr>
<td>{medal} <strong>{row['razon_social']}</strong></td>
<td style='font-size:0.75rem;'>{row['ciudad']}</td>
<td style='font-size:0.75rem;color:{CANAL_COLORS.get(row["canal"], MID)};font-weight:600;'>{row['canal']}</td>
<td style='font-weight:700;color:{TEAL};'>{cop_fmt(row['ventas'])}</td>
<td style='color:{"#15803D" if row["brecha"]>=0 else "#991B1B"};font-weight:600;'>{brecha_str}</td>
<td style='font-weight:800;'>{row['cumpl_pct']:.0f}%</td>
<td>{badge}</td>
</tr>
            """
        st.markdown(f"""
<table class="semaforo-table">
<thead><tr><th>Cliente</th><th>Ciudad</th><th>Canal</th>
<th>Ventas Real</th><th>Brecha</th><th>Cumpl%</th><th>Estado</th></tr></thead>
<tbody>{rows_c}</tbody>
</table>
        """, unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)

    st.markdown(f"""
<div class="insight-box">
<div class="insight-title">💡 Hallazgo Comercial · Clientes</div>
<div class="insight-body">
            El <strong>Canal Institucional</strong> concentra el mayor volumen de facturación Q1.
<strong>Farmacias Colsubsidio</strong> y <strong>Clínica Medicentro</strong> son los clientes ancla del período.
<strong>Droguería La Salud</strong> lidera con el mejor índice de cumplimiento (123%).
<strong>Distribuidora MediFarma</strong> y <strong>Farmacia San Rafael</strong> requieren plan de recuperación urgente,
            con brechas negativas de COP −$3.8M y −$5.3M respectivamente frente al acumulado de meta.
</div>
</div>
    """, unsafe_allow_html=True)


# ══════════════════════════════════════════════
# PÁGINA 4 — PROYECCIONES & MODELOS
# ══════════════════════════════════════════════
with tab4:

    st.markdown(f"""
<div class="model-box">
<div class="model-title">🔬 Motor Analítico Avanzado — Modelos Predictivos</div>
<div style="font-size:0.87rem; color:{DARK}; line-height:1.75;">
            Esta sección integra dos modelos cuantitativos sobre los datos reales de Q1 2026:
<strong style="color:{ORANGE};">Prophet</strong> para la proyección de demanda (Q2 2026)
            y un modelo de <strong style="color:{ORANGE};">Elasticidad Comercial</strong> OLS para simular
            el impacto de cambios en metas sobre el desempeño real del equipo de ventas.
</div>
</div>
    """, unsafe_allow_html=True)

    model_tab1, model_tab2 = st.tabs(["📈 Modelo A — Prophet Forecasting", "📐 Modelo B — Elasticidad Comercial"])

    # ── MODELO A: PROPHET ──
    with model_tab1:
        col_cfg, col_chart = st.columns([2, 5], gap="large")

        with col_cfg:
            st.markdown(f'<p style="font-size:0.78rem;font-weight:700;color:{TEAL};text-transform:uppercase;letter-spacing:.06em;">⚙️ Parámetros del Modelo</p>', unsafe_allow_html=True)
            forecast_periods = st.slider("Períodos a proyectar (meses)", 1, 6, 3, key="prophet_periods")
            confidence_level = st.selectbox("Banda de confianza", ["80%", "95%"], index=0)
            show_components   = st.checkbox("Mostrar componentes del modelo", value=False)
            show_synthetic = st.checkbox("Mostrar datos históricos sintéticos", value=True)

            st.markdown(f"""
<div style="background:{TEAL_LIGHT};border-radius:10px;padding:14px;margin-top:12px;">
<p style="font-size:0.72rem;font-weight:700;color:{TEAL_DARK};text-transform:uppercase;margin:0 0 8px 0;">ℹ️ Metodología</p>
<p style="font-size:0.78rem;color:{DARK};line-height:1.65;margin:0;">
                    Prophet infiere patrones de <strong>tendencia, estacionalidad anual y mensual</strong>
                    desde una serie de 36 meses. Los datos de 2024–2025 son sintéticos con CAGR sectorial
                    del <strong>8% anual</strong> y estacionalidad farmacéutica calibrada.
                    Q1 2026 son los datos <strong>reales del caso</strong>.
</p>
</div>
            """, unsafe_allow_html=True)

        with col_chart:
            with st.spinner("⚙️ Ejecutando modelo Prophet..."):
                try:
                    from models.prophet_forecast import run_prophet_forecast, build_historical_series

                    # Usar trx completo (no filtrado) para el modelo
                    forecast_df, history_df, q2_total, growth_pct = run_prophet_forecast(
                        trx,
                        periods=forecast_periods,
                        include_history=True
                    )

                    # Separar histórico y forecast
                    cutoff = pd.Timestamp("2026-03-01")
                    fc_future  = forecast_df[forecast_df["ds"] > cutoff].copy()
                    fc_history = forecast_df[forecast_df["ds"] <= cutoff].copy()

                    fig_prophet = go.Figure()

                    # Histórico sintético (2023-2025)
                    if show_synthetic:
                        synth = history_df[history_df["ds"] < pd.Timestamp("2026-01-01")]
                        fig_prophet.add_trace(go.Scatter(
                            x=synth["ds"], y=synth["y"] / 1e6,
                            name="Histórico sintético (2023–2025)",
                            mode="lines",
                            line=dict(color=MID, width=1.5, dash="dot"),
                            opacity=0.6,
                        ))

                    # Datos reales Q1 2026
                    real_q1 = history_df[history_df["ds"] >= pd.Timestamp("2026-01-01")]
                    fig_prophet.add_trace(go.Scatter(
                        x=real_q1["ds"], y=real_q1["y"] / 1e6,
                        name="Ventas Reales Q1 2026",
                        mode="markers+lines",
                        line=dict(color=TEAL, width=3),
                        marker=dict(size=10, color=TEAL, line=dict(color=WHITE, width=2)),
                    ))

                    # Banda de confianza del forecast
                    lo_col = "yhat_lower"
                    hi_col = "yhat_upper"

                    fig_prophet.add_trace(go.Scatter(
                        x=pd.concat([fc_future["ds"], fc_future["ds"][::-1]]),
                        y=pd.concat([fc_future[hi_col] / 1e6, fc_future[lo_col][::-1] / 1e6]),
                        fill="toself",
                        fillcolor="rgba(233, 108, 36, 0.2)",
                        line=dict(color="rgba(0,0,0,0)"),
                        name=f"Banda de confianza {confidence_level}",
                        showlegend=True,
                    ))

                    # Línea de forecast
                    fig_prophet.add_trace(go.Scatter(
                        x=fc_future["ds"], y=fc_future["yhat"] / 1e6,
                        name="Proyección Q2 2026 (Prophet)",
                        mode="lines+markers",
                        line=dict(color=ORANGE, width=3, dash="dash"),
                        marker=dict(size=10, color=ORANGE, symbol="diamond",
                                    line=dict(color=WHITE, width=2)),
                    ))

                    # Línea separadora Q1→Q2
                    fig_prophet.add_vline(
                        x=pd.Timestamp("2026-04-01").timestamp() * 1000,
                        line_dash="dot", line_color=TEAL, line_width=1.5,
                        annotation_text="▶ Inicio Q2",
                        annotation_font=dict(size=10, color=TEAL),
                        annotation_position="top right",
                    )

                    plotly_defaults(fig_prophet, height=420)
                    fig_prophet.update_layout(
                        title=dict(text="📈 Prophet Forecast · Ventas Mensuales 2023–2026",
                                   font=dict(size=14, color=DARK), x=0.0),
                        xaxis=dict(title="Período"),
                        yaxis=dict(title="Ventas COP (Millones)", ticksuffix=" M"),
                    )

                    st.plotly_chart(fig_prophet, use_container_width=True, config={"displayModeBar": False})

                    # KPIs del modelo
                    q1_total = trx["ventas_real_cop"].sum()
                    k1, k2, k3 = st.columns(3)
                    with k1:
                        st.metric("📊 Q1 2026 Real", cop_fmt(q1_total))
                    with k2:
                        st.metric(f"🔮 Proyección Q2 ({forecast_periods} meses)",
                                  cop_fmt(q2_total),
                                  f"{'+' if growth_pct >= 0 else ''}{growth_pct:.1f}% vs Q1")
                    with k3:
                        monthly_avg_q2 = q2_total / forecast_periods
                        st.metric("📅 Promedio Mensual Q2", cop_fmt(monthly_avg_q2))

                    # Tabla de proyecciones mensuales
                    st.markdown('<div class="section-card" style="margin-top:16px;">', unsafe_allow_html=True)
                    st.markdown('<div class="section-title">📋 Proyección Mensual Detallada</div>', unsafe_allow_html=True)
                    proj_table = fc_future[["ds", "yhat", "yhat_lower", "yhat_upper"]].copy()
                    proj_table["ds"] = proj_table["ds"].dt.strftime("%b %Y")
                    proj_table["yhat"] = proj_table["yhat"].apply(cop_fmt)
                    proj_table["yhat_lower"] = proj_table["yhat_lower"].apply(cop_fmt)
                    proj_table["yhat_upper"] = proj_table["yhat_upper"].apply(cop_fmt)
                    proj_table.columns = ["Período", "Proyección Central", "Límite Inferior", "Límite Superior"]
                    st.dataframe(proj_table, use_container_width=True, hide_index=True)
                    st.markdown('</div>', unsafe_allow_html=True)

                    if show_components:
                        from models.prophet_forecast import get_prophet_components
                        comps = get_prophet_components(trx)
                        fig_comp = make_subplots(rows=2, cols=1,
                            subplot_titles=("Tendencia", "Estacionalidad Anual"),
                            vertical_spacing=0.25)
                        fig_comp.add_trace(
                            go.Scatter(x=comps["ds"], y=comps["trend"]/1e6,
                                       line=dict(color=TEAL, width=2), name="Tendencia"),
                            row=1, col=1)
                        fig_comp.add_trace(
                            go.Scatter(x=comps["ds"], y=comps["yearly"],
                                       line=dict(color=ORANGE, width=2), name="Estacional"),
                            row=2, col=1)
                        fig_comp.update_layout(height=400, paper_bgcolor=WHITE,
                                               plot_bgcolor=WHITE, showlegend=False,
                                               font=dict(family="Poppins"))
                        st.plotly_chart(fig_comp, use_container_width=True, config={"displayModeBar": False})

                except Exception as e:
                    st.warning(f"⚠️ Nota: Prophet requiere instalación adicional (`pip install prophet`). Error: {str(e)[:200]}")
                    st.info("💡 Mostrando proyección lineal como alternativa.")

                    # Fallback: regresión lineal por mes
                    from sklearn.linear_model import LinearRegression
                    monthly_v = trx.groupby("mes")["ventas_real_cop"].sum().reset_index()
                    X_lin = monthly_v["mes"].values.reshape(-1, 1)
                    y_lin = monthly_v["ventas_real_cop"].values
                    lin = LinearRegression().fit(X_lin, y_lin)
                    future_months = np.array([[4], [5], [6]])
                    proj_vals = lin.predict(future_months)
                    labels = ["Ene-26", "Feb-26", "Mar-26"]
                    proj_labels = ["Abr-26", "May-26", "Jun-26"]
                    fig_lin = go.Figure()
                    fig_lin.add_trace(go.Scatter(
                        x=labels, y=y_lin / 1e6, name="Real Q1",
                        mode="markers+lines", line=dict(color=TEAL, width=3)))
                    fig_lin.add_trace(go.Scatter(
                        x=proj_labels, y=proj_vals / 1e6, name="Proyección Q2",
                        mode="markers+lines", line=dict(color=ORANGE, width=3, dash="dash")))
                    plotly_defaults(fig_lin, height=380)
                    fig_lin.update_yaxes(ticksuffix=" M")
                    st.plotly_chart(fig_lin, use_container_width=True, config={"displayModeBar": False})
                    q2_total = sum(proj_vals)
                    q1_total = trx["ventas_real_cop"].sum()
                    growth_pct = (q2_total - q1_total) / q1_total * 100
                    st.metric("🔮 Proyección Q2", cop_fmt(q2_total),
                              f"{growth_pct:+.1f}% vs Q1")

        st.markdown(f"""
<div class="insight-box">
<div class="insight-title">📖 Interpretación del Modelo Prophet</div>
<div class="insight-body">
                Prophet descompone la serie en <strong>tendencia + estacionalidad anual + estacionalidad mensual</strong>,
                capturando el patrón farmacéutico colombiano (picos en Enero y Octubre, baja en julio–agosto).
                La proyección Q2 incorpora el momentum positivo de Q1 y sugiere una continuación del crecimiento.
                Los análistas deben validar estos resultados con el pipeline real de representantes antes de comprometer
                la proyección ante la Gerencia Comercial.
</div>
</div>
        """, unsafe_allow_html=True)

    # ── MODELO B: ELASTICIDAD ──
    with model_tab2:
        col_elas_cfg, col_elas_chart = st.columns([2, 5], gap="large")

        with col_elas_cfg:
            st.markdown(f'<p style="font-size:0.78rem;font-weight:700;color:{ORANGE};text-transform:uppercase;letter-spacing:.06em;">⚙️ Simulador de Elasticidad</p>', unsafe_allow_html=True)

            vendedor_opts = ["Equipo Completo"] + sorted(trx["nombre"].unique().tolist())
            sel_v_elasticidad = st.selectbox("Vendedor a simular", vendedor_opts, key="elas_vendor")

            delta_meta_pct = st.slider(
                "Variación en la Meta (%)",
                min_value=-30, max_value=50, value=10, step=5,
                key="elas_delta",
                help="Simula el impacto de cambiar la meta asignada sobre el desempeño proyectado"
            )

            st.markdown(f"""
<div style="background:{ORANGE_LIGHT};border-radius:10px;padding:14px;margin-top:12px;">
<p style="font-size:0.72rem;font-weight:700;color:{ORANGE_DARK};text-transform:uppercase;margin:0 0 8px 0;">ℹ️ Metodología</p>
<p style="font-size:0.78rem;color:{DARK};line-height:1.65;margin:0;">
                    La <strong>elasticidad comercial</strong> mide cuánto cambian las ventas reales
                    cuando se modifica la meta asignada (proxy de presión comercial).
                    Modelo OLS mínimos cuadrados con proyección híbrida (OLS 60% + Elasticidad directa 40%).
</p>
</div>
            """, unsafe_allow_html=True)

        with col_elas_chart:
            from models.elasticity_model import (
                compute_elasticity, simulate_elasticity, build_elasticity_curve
            )

            # Calcular elasticidad
            elas_result = compute_elasticity(trx)

            # Simulación
            if sel_v_elasticidad == "Equipo Completo":
                sim = simulate_elasticity(elas_result, delta_meta_pct, df_trx=trx)
            else:
                # Buscar código del vendedor
                v_code = trx[trx["nombre"] == sel_v_elasticidad]["cod_vendedor"].iloc[0]
                sim = simulate_elasticity(elas_result, delta_meta_pct, vendedor=v_code, df_trx=trx)

            # Métricas de elasticidad
            e = elas_result["elasticity_coef"]
            r2 = elas_result["r_squared"]
            p  = elas_result["p_value"]

            # KPI Cards de elasticidad
            ek1, ek2, ek3 = st.columns(3)
            with ek1:
                color_e = SUCCESS if e > 0.7 else WARNING_COL if e > 0.4 else DANGER
                st.markdown(f"""
<div class="kpi-card" style="border-top:4px solid {color_e};border-radius:14px;padding:18px;">
<div class="kpi-label">Coef. de Elasticidad</div>
<div class="kpi-value" style="color:{color_e};font-size:2rem;">{e:.3f}</div>
<div class="kpi-sub">{'Alta' if e>1 else 'Moderada' if e>0.5 else 'Baja'} elasticidad</div>
</div>
                """, unsafe_allow_html=True)
            with ek2:
                st.markdown(f"""
<div class="kpi-card" style="border-top:4px solid {TEAL};border-radius:14px;padding:18px;">
<div class="kpi-label">R² del Modelo</div>
<div class="kpi-value" style="color:{TEAL};font-size:2rem;">{r2:.3f}</div>
<div class="kpi-sub">Bondad de ajuste OLS</div>
</div>
                """, unsafe_allow_html=True)
            with ek3:
                sig_color = SUCCESS if p < 0.05 else WARNING_COL
                st.markdown(f"""
<div class="kpi-card" style="border-top:4px solid {sig_color};border-radius:14px;padding:18px;">
<div class="kpi-label">P-Valor</div>
<div class="kpi-value" style="color:{sig_color};font-size:2rem;">{p:.4f}</div>
<div class="kpi-sub">{'✅ Significativo' if p < 0.05 else '⚠️ Baja significancia'} (α=0.05)</div>
</div>
                """, unsafe_allow_html=True)

            st.markdown("<br>", unsafe_allow_html=True)

            # ── Curva de elasticidad ──
            meta_base = trx["meta_cop"].mean()
            curve_df = build_elasticity_curve(elas_result, meta_base)

            fig_elas = go.Figure()

            # Área bajo la curva
            fig_elas.add_trace(go.Scatter(
                x=curve_df["delta_pct"],
                y=curve_df["ventas_proyectadas_cop"] / 1e6,
                mode="lines",
                name="Ventas Proyectadas",
                line=dict(color=TEAL, width=3),
                fill="tozeroy",
                fillcolor="rgba(0, 139, 125, 0.15)",
            ))

            # Punto actual (delta = 0)
            current_pt = curve_df[curve_df["delta_pct"] == 0].iloc[0]
            fig_elas.add_trace(go.Scatter(
                x=[0], y=[current_pt["ventas_proyectadas_cop"] / 1e6],
                mode="markers",
                name="Punto Actual",
                marker=dict(size=14, color=TEAL, symbol="circle",
                            line=dict(color=WHITE, width=3)),
            ))

            # Punto simulado
            sim_meta_pct = delta_meta_pct
            sim_pt = curve_df[curve_df["delta_pct"] == min(curve_df["delta_pct"].tolist(),
                                                             key=lambda x: abs(x - sim_meta_pct))]
            if not sim_pt.empty:
                fig_elas.add_trace(go.Scatter(
                    x=[sim_pt["delta_pct"].values[0]],
                    y=[sim_pt["ventas_proyectadas_cop"].values[0] / 1e6],
                    mode="markers+text",
                    name=f"Simulación ({delta_meta_pct:+d}%)",
                    marker=dict(size=14, color=ORANGE, symbol="diamond",
                                line=dict(color=WHITE, width=2)),
                    text=[f"  {cop_fmt(sim_pt['ventas_proyectadas_cop'].values[0])}"],
                    textposition="top right",
                    textfont=dict(size=10, color=ORANGE, family="Poppins"),
                ))

            # Líneas de referencia
            fig_elas.add_vline(x=0, line_dash="dot", line_color=MID, line_width=1)
            fig_elas.add_vline(x=delta_meta_pct, line_dash="dash",
                               line_color=ORANGE, line_width=1.5,
                               annotation_text=f"+{delta_meta_pct}% Meta",
                               annotation_font=dict(size=10, color=ORANGE))

            plotly_defaults(fig_elas, height=380)
            fig_elas.update_layout(
                title=dict(text=f"📐 Curva de Elasticidad · {sel_v_elasticidad}",
                           font=dict(size=14, color=DARK), x=0.0),
                xaxis=dict(title="Variación en Meta (%)", ticksuffix="%"),
                yaxis=dict(title="Ventas Proyectadas (M COP)", ticksuffix=" M"),
            )

            st.plotly_chart(fig_elas, use_container_width=True, config={"displayModeBar": False})

            # Scatter OLS: Meta vs Ventas reales + línea de regresión
            fig_ols = go.Figure()
            df_fit = elas_result["df_fitted"]
            scatter_colors_elas = [SEMAFORO_COLORS.get(s, MID) for s in df_fit["semaforo"]]
            fig_ols.add_trace(go.Scatter(
                x=df_fit["meta_cop"] / 1e6,
                y=df_fit["ventas_real_cop"] / 1e6,
                mode="markers",
                name="Observaciones Q1",
                marker=dict(size=12, color=scatter_colors_elas,
                            line=dict(color=WHITE, width=2)),
                text=df_fit.get("nombre", df_fit["cod_vendedor"]),
                hovertemplate="<b>%{text}</b><br>Meta: $%{x:.1f}M<br>Ventas: $%{y:.1f}M<extra></extra>",
            ))
            # Línea OLS
            x_range = np.linspace(df_fit["meta_cop"].min(), df_fit["meta_cop"].max(), 50)
            y_pred_range = elas_result["beta_0"] + elas_result["beta_1"] * x_range
            fig_ols.add_trace(go.Scatter(
                x=x_range / 1e6, y=y_pred_range / 1e6,
                mode="lines", name=f"OLS (R²={r2:.3f})",
                line=dict(color=ORANGE, width=2.5, dash="dash"),
            ))
            plotly_defaults(fig_ols, height=320)
            fig_ols.update_layout(
                title=dict(text="📉 Regresión OLS · Meta → Ventas",
                           font=dict(size=13, color=DARK)),
                xaxis=dict(title="Meta COP (M)", ticksuffix=" M"),
                yaxis=dict(title="Ventas Real (M)", ticksuffix=" M"),
            )
            st.plotly_chart(fig_ols, use_container_width=True, config={"displayModeBar": False})

        # Cuadro de resultado de la simulación
        inc_color = SUCCESS if sim.get("incremento_cop", 0) >= 0 else DANGER
        st.markdown(f"""
<div class="model-box">
<div class="model-title">🧮 Resultado de Simulación · {sim.get('vendedor','Global')} · Meta {delta_meta_pct:+d}%</div>
<div style="display:grid;grid-template-columns:repeat(4,1fr);gap:16px;margin-top:12px;">
<div style="text-align:center;">
<div style="font-size:0.7rem;color:{MID};text-transform:uppercase;font-weight:700;">Meta Actual</div>
<div style="font-size:1.4rem;font-weight:800;color:{DARK};">{cop_fmt(sim.get('meta_actual_cop',0))}</div>
</div>
<div style="text-align:center;">
<div style="font-size:0.7rem;color:{MID};text-transform:uppercase;font-weight:700;">Meta Nueva</div>
<div style="font-size:1.4rem;font-weight:800;color:{ORANGE};">{cop_fmt(sim.get('meta_nueva_cop',0))}</div>
</div>
<div style="text-align:center;">
<div style="font-size:0.7rem;color:{MID};text-transform:uppercase;font-weight:700;">Ventas Proyectadas</div>
<div style="font-size:1.4rem;font-weight:800;color:{TEAL};">{cop_fmt(sim.get('ventas_proyectadas_cop',0))}</div>
</div>
<div style="text-align:center;">
<div style="font-size:0.7rem;color:{MID};text-transform:uppercase;font-weight:700;">Incremento Esperado</div>
<div style="font-size:1.4rem;font-weight:800;color:{inc_color};">{'+' if sim.get('incremento_cop',0)>=0 else ''}{cop_fmt(sim.get('incremento_cop',0))} ({sim.get('incremento_pct',0):+.1f}%)</div>
</div>
</div>
</div>
        """, unsafe_allow_html=True)

        st.markdown(f"""
<div class="insight-box">
<div class="insight-title">📖 Interpretación de Elasticidad</div>
<div class="insight-body">
                {elas_result['interpretation']}<br><br>
                La ecuación del modelo OLS es: <strong>Ventas = {elas_result['beta_0']:,.0f} + {elas_result['beta_1']:.4f} × Meta</strong>
                (R² = {r2:.3f}). Un incremento del <strong>{delta_meta_pct}%</strong> en la meta asignada generaría
                ventas proyectadas de <strong>{cop_fmt(sim.get('ventas_proyectadas_cop', 0))}</strong>, representando
                un cambio de <strong>{sim.get('incremento_pct', 0):+.1f}%</strong> sobre el desempeño actual.
</div>
</div>
        """, unsafe_allow_html=True)


# ─────────────────────────────────────────────
# FOOTER
# ─────────────────────────────────────────────
st.markdown(f"""
<div class="pl-footer">
<strong>Laboratorios PharmaLife S.A.S.</strong> · NIT 830.412.765-1 · Bogotá, Colombia<br>
    Desarrollado para <strong>Eunoia Consulting</strong> · Proceso de Selección Analista BI/Datos · Cartagena, Abril 2026<br>
<span style="font-style:italic;color:{MID};">Analista: Fayder Arroyo Herazo · Stack: Streamlit · Plotly · Prophet · Scikit-learn</span>
</div>
""", unsafe_allow_html=True)
