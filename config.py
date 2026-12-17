# =====================================================================
#  config.py — Couleurs, constantes et thème de l'application
#  Importé par tous les autres fichiers.
# =====================================================================

import streamlit as st                          # interface web
import plotly.express as px                     # réglages par défaut des graphiques Plotly
from pathlib import Path                        # chemins des images

# Palette « tech » : des bleus + un cyan électrique pour faire ressortir l'essentiel
MARINE = "#0B2545"
BLEU = "#1F4E79"
BLEU_MOYEN = "#2E75B6"
BLEU_CLAIR = "#9DC3E6"
BLEU_PALE = "#EAF1F8"
ACCENT = "#00B4FF"                                # cyan électrique
NUIT = "#050F24"                                  # bleu nuit (barre latérale, bandeaux)
BLEUS = [BLEU, BLEU_MOYEN, "#5B9BD5", BLEU_CLAIR, "#BDD7EE", "#DEEBF7"]

# Informations du cours (affichées dans le menu, l'accueil et le pied de page)
MODULE = "LLMs & IA au service du marketing"
ENSEIGNANT = "Mano Joseph Mathew"

# Conversion dollars -> euros (taux moyen d'octobre 2026, Banque de France : 1 € = 1,1202 $)
TAUX_USD_EUR = 1 / 1.1202

# Images (logos) : rangées dans le dossier "images", à côté de marketing.py
IMAGES = Path(__file__).parent / "images"
LOGO_EFREI = IMAGES / "logo_efrei.png"
ECHO = IMAGES / "echo.png"                       # illustration du chatbot (robot burger)

px.defaults.color_discrete_sequence = BLEUS     # couleurs par défaut des graphiques Plotly
px.defaults.template = "plotly_white"           # fond blanc, grille légère


def appliquer_theme():
    """Applique le thème « tech » bleu de l'application (CSS)."""
    st.markdown(f"""
    <style>
    /* Polices : Space Grotesk (titres) et JetBrains Mono (chiffres, style « code ») */
    @import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;700&family=JetBrains+Mono:wght@500;700&display=swap');
    h1, h2, h3, h4, h5 {{ font-family: 'Space Grotesk', sans-serif !important; color: {MARINE} !important; }}

    /* Fond de la page : une grille très légère, façon écran technique */
    [data-testid="stAppViewContainer"] {{
        background-color: #F4F8FF;
        background-image: linear-gradient(rgba(0,120,255,0.05) 1px, transparent 1px),
                          linear-gradient(90deg, rgba(0,120,255,0.05) 1px, transparent 1px);
        background-size: 32px 32px; }}

    /* Barre latérale sombre (bleu nuit) avec texte clair */
    [data-testid="stSidebar"] {{ background: linear-gradient(180deg, {NUIT}, {MARINE}); }}
    [data-testid="stSidebar"] * {{ color: #DCE8F5; }}
    [data-testid="stSidebar"] h2 {{ color: white !important; }}
    [data-testid="stSidebar"] [data-testid="stFileUploaderDropzone"] button * {{ color: {MARINE} !important; }}
    /* Liste déroulante de la barre latérale : texte foncé sur fond clair, titre du filtre en clair */
    [data-testid="stSidebar"] [data-testid="stSelectbox"] * {{ color: {MARINE} !important; -webkit-text-fill-color: {MARINE}; }}
    [data-testid="stSidebar"] [data-testid="stSelectbox"] [data-testid="stWidgetLabel"] * {{
        color: #DCE8F5 !important; -webkit-text-fill-color: #DCE8F5; }}
    [data-testid="stSidebar"] [data-testid="stFileUploaderDropzone"] {{
        background: rgba(255,255,255,0.06); border: 1px dashed {ACCENT}; }}
    .logo-menu {{ background: white; border-radius: 12px; padding: 10px 12px; width: 190px;
                  box-shadow: 0 0 18px rgba(0,180,255,0.35); }}

    /* Cartes encadrées : bordure bleue fine, lueur cyan au survol */
    [data-testid="stVerticalBlockBorderWrapper"], [data-testid="stVerticalBlock"][class*="border"] {{
        background: white; border-color: rgba(0,120,255,0.22) !important; border-radius: 14px !important;
        transition: box-shadow 0.25s, border-color 0.25s; }}
    [data-testid="stVerticalBlockBorderWrapper"]:hover {{
        border-color: {ACCENT} !important; box-shadow: 0 0 0 1px {ACCENT}, 0 8px 24px rgba(0,180,255,0.18); }}

    /* Chiffres clés en police « code » */
    [data-testid="stMetricValue"] {{ font-family: 'JetBrains Mono', monospace; color: {BLEU}; }}

    /* Boutons : dégradé bleu -> cyan, lueur au survol */
    .stButton > button, .stDownloadButton > button {{
        background: linear-gradient(90deg, {BLEU}, {BLEU_MOYEN}); color: white; border: none;
        border-radius: 10px; padding: 0.55rem 1.2rem; font-weight: 600; width: 100%;
        box-shadow: 0 3px 10px rgba(31, 78, 121, 0.25); transition: all 0.2s; }}
    .stButton > button:hover, .stDownloadButton > button:hover {{
        background: linear-gradient(90deg, {BLEU_MOYEN}, {ACCENT}); color: white;
        transform: translateY(-2px); box-shadow: 0 0 18px rgba(0,180,255,0.55); }}

    /* Onglets, curseurs et boutons radio en bleu (au lieu du rouge de Streamlit) */
    .stTabs [aria-selected="true"] {{ color: {BLEU} !important; }}
    .stTabs [data-baseweb="tab-highlight"], .react-aria-SelectionIndicator {{ background-color: {ACCENT} !important; }}
    [data-testid="stSlider"] [role="group"] > div,
    [data-testid="stSlider"] [data-baseweb="slider"] {{ filter: hue-rotate(205deg) saturate(0.8) brightness(0.95); }}
    [data-testid="stRadioOption"]:has(input:checked) > div > div:first-child,
    [data-baseweb="radio"]:has(input:checked) > div:first-child {{ background-color: {ACCENT} !important; border-color: {ACCENT} !important; }}

    /* Bandeau de titre : bleu nuit, grille et lueur cyan */
    .bandeau {{ background: linear-gradient(120deg, {NUIT}, #0B3C8C 60%, #0077E6);
                background-image: linear-gradient(rgba(0,180,255,0.10) 1px, transparent 1px),
                                  linear-gradient(90deg, rgba(0,180,255,0.10) 1px, transparent 1px),
                                  linear-gradient(120deg, {NUIT}, #0B3C8C 60%, #0077E6);
                background-size: 28px 28px, 28px 28px, 100% 100%;
                color: white; padding: 30px 34px; border-radius: 16px; margin-bottom: 18px;
                border: 1px solid rgba(0,180,255,0.45); box-shadow: 0 0 30px rgba(0,150,255,0.30); }}
    .bandeau h1 {{ color: white !important; margin: 0; font-size: 2.3rem; }}
    .bandeau p {{ color: #BFE6FF; margin: 6px 0 0 0; font-size: 1.05rem; }}
    .bandeau a {{ color: {ACCENT}; font-weight: 600; }}

    /* Cartes de la boîte à outils et logos des expériences / formations */
    .outil {{ text-align: center; }}
    .outil img {{ height: 70px; margin: 6px 0 8px 0; }}
    .outil b {{ color: {MARINE}; font-size: 1.05rem; }}
    .outil span {{ color: gray; font-size: 0.88rem; }}
    .logo-carte {{ height: 115px; display: flex; align-items: center; justify-content: center;
                   margin-bottom: 10px; }}
    .logo-carte img {{ max-height: 115px; max-width: 80%; object-fit: contain; }}

    /* Zone de saisie du chatbot */
    [data-testid="stChatInput"] > div {{ border: 1px solid {BLEU_CLAIR} !important; }}
    [data-testid="stChatInput"] > div:focus-within {{ border-color: {ACCENT} !important;
                                                      box-shadow: 0 0 12px rgba(0,180,255,0.4); }}
    .pied {{ text-align: center; color: gray; font-size: 0.85rem; margin-top: 30px;
             font-family: 'JetBrains Mono', monospace; }}
    </style>
    """, unsafe_allow_html=True)
