import streamlit as st
import pandas as pd
import numpy as np
import scipy.stats as stats
import statsmodels.api as sm
from sklearn.preprocessing import StandardScaler, MinMaxScaler
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score
import matplotlib.pyplot as plt
import seaborn as sns
import hashlib

# -----------------------------------------------------------------------------
# CONFIGURACIÓN DE PÁGINA Y ESTÉTICA CYBER-TECH HUD
# -----------------------------------------------------------------------------
st.set_page_config(
    page_title="CYBERARENA // TELEMETRY CORE",
    page_icon="⚡",
    layout="wide"
)

# Inyección de CSS personalizado (Estilo HUD Tecnológico / Cyberpunk)
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@500;700;900&family=JetBrains+Mono:wght@400;600&display=swap');

    /* Fondo principal oscuro tipo consola */
    .stApp {
        background: radial-gradient(circle at 15% 15%, #111927 0%, #070b12 60%, #030508 100%);
        color: #e2e8f0;
    }

    /* Tipografía futurista para encabezados */
    h1, h2, h3 {
        font-family: 'Orbitron', sans-serif !important;
        letter-spacing: 1px;
        color: #00f5d4 !important;
        text-shadow: 0 0 10px rgba(0, 245, 212, 0.35);
    }

    /* Barra lateral tecnológica */
    section[data-testid="stSidebar"] {
        background-color: #0a0f1a !important;
        border-right: 1px solid #00f5d444;
    }

    /* Tarjetas KPI estilo HUD (ajustadas para que el texto no se recorte) */
    div[data-testid="stMetric"] {
        background: linear-gradient(135deg, rgba(16, 24, 39, 0.9), rgba(10, 15, 26, 0.95));
        border: 1px solid #00f5d466;
        border-left: 4px solid #00f5d4;
        border-radius: 8px;
        padding: 14px 16px;
        box-shadow: 0 0 15px rgba(0, 245, 212, 0.12);
    }
    div[data-testid="stMetricLabel"] {
        font-family: 'JetBrains Mono', monospace !important;
        color: #94a3b8 !important;
        font-size: 0.78rem !important;
        text-transform: uppercase;
    }
    div[data-testid="stMetricValue"] {
        font-family: 'Orbitron', sans-serif !important;
        font-size: clamp(1.1rem, 1.5vw, 1.45rem) !important;
        color: #ffffff !important;
        text-shadow: 0 0 8px rgba(0, 245, 212, 0.5);
        white-space: nowrap;
    }

    /* Pestañas estilo consola */
    button[data-baseweb="tab"] {
        font-family: 'JetBrains Mono', monospace !important;
        font-weight: 600;
        color: #94a3b8 !important;
        border-radius: 6px 6px 0 0;
    }
    button[data-baseweb="tab"][aria-selected="true"] {
        color: #00f5d4 !important;
        border-bottom: 2px solid #00f5d4 !important;
        background-color: rgba(0, 245, 212, 0.08) !important;
    }

    /* Banners personalizados */
    .cyber-banner {
        background: linear-gradient(90deg, rgba(0,245,212,0.12) 0%, rgba(255,0,127,0.12) 100%);
        border: 1px solid #00f5d455;
        border-radius: 10px;
        padding: 16px 22px;
        margin-bottom: 20px;
        font-family: 'JetBrains Mono', monospace;
    }
</style>
""", unsafe_allow_html=True)

# Configuración de estilo oscuro para Matplotlib / Seaborn
plt.style.use("dark_background")
plt.rcParams.update({
    "axes.facecolor": "#0d1321",
    "figure.facecolor": "#0a0f1a",
    "axes.edgecolor": "#00f5d455",
    "grid.color": "#1e293b",
    "text.color": "#e2e8f0",
    "axes.labelcolor": "#94a3b8",
    "xtick.color": "#94a3b8",
