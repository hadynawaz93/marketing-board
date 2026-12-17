# =====================================================================
#  page_accueil.py — Page d'accueil : présentation et plan de l'application
# =====================================================================

import streamlit as st
from config import *                            # couleurs et constantes
from outils import *                            # petites fonctions (bandeau, euros, chiffre_cle…)
from donnees import donnees_par_defaut


def aller_a(page):
    """Change la page choisie dans le menu (appelé par les boutons « Ouvrir »)."""
    st.session_state["page"] = page


def afficher():
    """Affiche la page Accueil."""
    # En-tête : logo Efrei à gauche, bandeau de bienvenue à droite
    col_logo, col_titre = st.columns([1.3, 4.7], vertical_alignment="center")
    with col_logo:
        logo = image_html("logo_efrei.png").replace("<img", "<img style='width:100%'")
        st.markdown(f'<div class="logo-menu" style="width:100%">{logo}</div>', unsafe_allow_html=True)
    with col_titre:
        bandeau("Bienvenue 👋",
                f"Portfolio data de <b>Hady Nawaz</b> · Licence Data Marketing & IA · Efrei Paris<br>"
                f"📚 Module : <b>{MODULE}</b> · 👨‍🏫 Enseignant : <b>{ENSEIGNANT}</b>")

    st.write("Cette application réunit **mon analyse marketing d'un vrai dataset clients** (iFood), "
             "les **stratégies** que j'en tire, **mon CV** et **Echo**, un chatbot qui répond à vos questions "
             "sur tout ça. Bonne visite !")

    # --- Les chiffres clés du projet (calculés sur le dataset) ---
    df = donnees_par_defaut()
    k1, k2, k3, k4 = st.columns(4)
    chiffre_cle(k1, "👥 Clients analysés", f"{len(df):,}".replace(",", " "), "après nettoyage")
    chiffre_cle(k2, "🛒 Dépense moyenne", euros(df["Depenses_totales"].mean()), "par client, sur 2 ans")
    chiffre_cle(k3, "📣 Dernière campagne", pourcentage(df["Response"].mean() * 100), "de réponse (la meilleure)")
    chiffre_cle(k4, "🎯 Segments clients", "4", "une stratégie pour chacun")

    # --- Le parcours conseillé : une carte par page, avec un bouton pour y aller ---
    st.markdown("### 🧭 Le parcours")
    etapes = [
        ("📈", "Marketing board", "Les chiffres clés et les graphiques du dataset iFood, avec des filtres.", "📈 Marketing board"),
        ("🎯", "Segments", "4 groupes de clients et l'action marketing adaptée à chacun.", "🎯 Segments & stratégies"),
        ("👤", "Portfolio", "Mon parcours, mes compétences et mes projets.", "👤 Portfolio"),
        ("💬", "Echo", "Le chatbot burger : posez-lui vos questions.", "💬 Echo (chatbot)"),
    ]
    for colonne, (icone, titre, texte, page) in zip(st.columns(4), etapes):
        with colonne.container(border=True):
            st.markdown(f"<div style='font-size:2.2rem;text-align:center'>{icone}</div>", unsafe_allow_html=True)
            st.markdown(f"##### {titre}")
            st.caption(texte)
            st.button("Ouvrir", key=f"ouvrir_{titre}", on_click=aller_a, args=(page,), width="stretch")

    # --- Les outils utilisés ---
    with st.container(border=True):
        gauche, droite = st.columns([1, 4], vertical_alignment="center")
        with gauche:
            st.markdown(f'<div class="outil">{image_html("python.png")}</div>', unsafe_allow_html=True)
        with droite:
            st.markdown("**Réalisé en Python** avec Streamlit (interface), pandas (données) et "
                        "Plotly, Altair, HoloViews (graphiques). Le code est réparti en plusieurs fichiers : "
                        "un par page, plus la configuration, les outils et les données.")
