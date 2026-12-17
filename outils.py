# =====================================================================
#  outils.py — Petites fonctions réutilisables
#  Bandeau, images, mise en forme des nombres, chiffres clés, HoloViews.
# =====================================================================

import streamlit as st
import holoviews as hv                          # graphiques HoloViews
from bokeh.embed import file_html               # HoloViews -> page HTML
from bokeh.resources import CDN
import streamlit.components.v1 as components    # afficher du HTML (anciennes versions)
import base64                                   # intégrer une image dans du HTML
from config import IMAGES

hv.extension("bokeh")


def bandeau(titre, sous_titre):
    """Affiche un bandeau de titre en dégradé bleu."""
    st.markdown(f'<div class="bandeau"><h1>{titre}</h1><p>{sous_titre}</p></div>',
                unsafe_allow_html=True)


def image_html(nom_fichier):
    """Renvoie une balise <img> HTML pour une image du dossier "images" (vide si le fichier manque)."""
    chemin = IMAGES / nom_fichier
    if not chemin.exists():
        return ""
    code = base64.b64encode(chemin.read_bytes()).decode()
    return f'<img src="data:image/png;base64,{code}">'


def carte_outil(colonne, fichier, nom, usage):
    """Affiche une carte avec le logo d'un outil, son nom et à quoi il me sert."""
    with colonne.container(border=True):
        st.markdown(f'<div class="outil">{image_html(fichier)}<br><b>{nom}</b><br><span>{usage}</span></div>',
                    unsafe_allow_html=True)


def logo_carte(fichier):
    """Affiche le logo d'une entreprise ou d'une école en haut d'une carte (toujours à la même hauteur)."""
    st.markdown(f'<div class="logo-carte">{image_html(fichier)}</div>', unsafe_allow_html=True)


def euros(valeur):
    """Formate un montant à la française : 51944.3 -> '51 944 €'."""
    return f"{valeur:,.0f} €".replace(",", " ")


def pourcentage(valeur):
    """Formate un pourcentage à la française : 15.04 -> '15,0 %'."""
    return f"{valeur:.1f} %".replace(".", ",")


def chiffre_cle(colonne, titre, valeur, detail=None):
    """Affiche un chiffre clé dans une carte encadrée.
    Un écart (+ ou -) s'affiche avec une flèche verte/rouge, une simple précision en petit texte gris."""
    with colonne.container(border=True):
        if detail and detail[0] in "+-":
            st.metric(titre, valeur, detail)
        else:
            st.metric(titre, valeur)
            if detail:
                st.caption(detail)


def afficher_holoviews(graphique, hauteur=420):
    """Transforme un graphique HoloViews en page HTML et l'affiche dans Streamlit."""
    html = file_html(hv.render(graphique, backend="bokeh"), CDN)
    if hasattr(st, "iframe"):
        st.iframe(html, height=hauteur)
    else:
        components.html(html, height=hauteur)
