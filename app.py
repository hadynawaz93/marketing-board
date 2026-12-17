# =====================================================================
#  PORTFOLIO + MARKETING BOARD — Hady NAWAZ
#  Licence Data Marketing & IA — Efrei Paris
#
#  app.py = le fichier principal : il règle la page, affiche le menu
#  et appelle la page choisie. Le reste du code est rangé dans :
#    config.py          : couleurs, constantes, thème
#    outils.py          : petites fonctions réutilisables
#    donnees.py         : chargement, nettoyage et segmentation du dataset
#    page_accueil.py    : page 1, l'accueil
#    page_board.py      : page 2, le Marketing board (dataset iFood)
#    page_segments.py   : page 3, segments clients et stratégies
#    page_portfolio.py  : page 4, mon CV interactif
#    page_echo.py       : page 5, Echo, le chatbot
#
#  Lancer : python -m streamlit run app.py
# =====================================================================

import streamlit as st

# Réglages de la page : doit être la toute 1re commande Streamlit
st.set_page_config(page_title="Hady Nawaz — Portfolio & Marketing board", page_icon="📊", layout="wide")

from config import appliquer_theme, MODULE, ENSEIGNANT   # thème + infos du cours
from outils import image_html                   # logo en HTML
import page_accueil, page_board, page_segments, page_portfolio, page_echo   # les 5 pages

appliquer_theme()

# ---------------------------------------------------------------------
# MENU DE NAVIGATION (barre latérale)
# ---------------------------------------------------------------------
# Logo en HTML (pleine résolution) : st.image le rendrait flou
logo = image_html("logo_efrei.png").replace("<img", "<img style='width:100%'")
st.sidebar.markdown(f'<div class="logo-menu">{logo}</div>', unsafe_allow_html=True)   # logo sur fond blanc
st.sidebar.markdown("## 📊 Hady Nawaz")
st.sidebar.caption("Licence Data Marketing & IA · Efrei Paris")
st.sidebar.caption(f"📚 Module : {MODULE}  \n👨‍🏫 Enseignant : {ENSEIGNANT}")
# Les pages, dans l'ordre du parcours (nom affiché dans le menu -> fichier de la page)
PAGES = {
    "🏠 Accueil": page_accueil,
    "📈 Marketing board": page_board,
    "🎯 Segments & stratégies": page_segments,
    "👤 Portfolio": page_portfolio,
    "💬 Echo (chatbot)": page_echo,
}
# key="page" : les boutons « Ouvrir » de l'accueil peuvent changer la page choisie
page = st.sidebar.radio("Navigation", list(PAGES), key="page")
st.sidebar.divider()

# On affiche la page choisie (chaque page a une fonction afficher())
PAGES[page].afficher()

# ---------------------------------------------------------------------
# PIED DE PAGE (sur toutes les pages)
# ---------------------------------------------------------------------
st.markdown(f'<div class="pied">Réalisé par <b>Hady Nawaz</b> · Module « {MODULE} » · '
            f'Enseignant : {ENSEIGNANT} · Efrei Paris · 2026</div>', unsafe_allow_html=True)
