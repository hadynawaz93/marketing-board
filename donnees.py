# =====================================================================
#  donnees.py — Chargement, nettoyage et segmentation du dataset iFood
#  Utilisé par l'Accueil, le Marketing board et la page Segments.
# =====================================================================

import io                                       # lire un fichier envoyé (en mémoire)
from pathlib import Path
import numpy as np
import pandas as pd
import streamlit as st
from config import TAUX_USD_EUR, ACCENT, BLEU, BLEU_MOYEN

# Fichier utilisé si l'utilisateur n'en choisit pas
FICHIER_DEFAUT = Path(__file__).parent / "data" / "marketing_campagne.csv"

# Les 4 segments clients, dans l'ordre d'importance, avec leur couleur et leur emoji
SEGMENTS = ["Champions", "Fort potentiel", "Petits budgets actifs", "Endormis"]
COULEURS_SEGMENTS = {"Champions": ACCENT, "Fort potentiel": BLEU,
                     "Petits budgets actifs": BLEU_MOYEN, "Endormis": "#A0AEC0"}
EMOJIS_SEGMENTS = {"Champions": "🏆", "Fort potentiel": "💎", "Petits budgets actifs": "🛒", "Endormis": "😴"}
RECENCE_ACTIVE = 50                             # moins de 50 jours sans achat = client « actif »


@st.cache_data                                  # le calcul n'est fait qu'une fois (plus rapide)
def preparer(contenu, nom):
    """Lit le fichier, le nettoie, ajoute les colonnes utiles et le segment de chaque client.
    Renvoie (tableau prêt, nombre de lignes au départ)."""
    if nom.endswith(".csv"):
        df = pd.read_csv(io.BytesIO(contenu))
    else:
        df = pd.read_excel(io.BytesIO(contenu))
    lignes_avant = len(df)

    # --- Nettoyage ---
    df = df.dropna(subset=["Income"])                          # revenus manquants
    df = df[df["Income"] < 200000]                             # revenu aberrant (666 666)
    df = df[df["Year_Birth"] > 1920]                           # années de naissance impossibles
    df = df[~df["Marital_Status"].isin(["Absurd", "YOLO"])]    # valeurs absurdes
    df = df.drop(columns=["Z_CostContact", "Z_Revenue"])       # colonnes constantes, inutiles

    # --- Conversion des dollars en euros ---
    colonnes_dollars = ["Income", "MntWines", "MntFruits", "MntMeatProducts",
                        "MntFishProducts", "MntSweetProducts", "MntGoldProds"]
    df[colonnes_dollars] = df[colonnes_dollars] * TAUX_USD_EUR

    # --- Nouvelles colonnes ---
    df["Age"] = 2014 - df["Year_Birth"]                        # les données datent de 2014
    df["Enfants"] = df["Kidhome"] + df["Teenhome"]
    df["Depenses_totales"] = df[["MntWines", "MntFruits", "MntMeatProducts",
                                 "MntFishProducts", "MntSweetProducts", "MntGoldProds"]].sum(axis=1)
    df["A_repondu"] = df["Response"].map({1: "Oui", 0: "Non"})
    df["Foyer"] = df["Marital_Status"].map({"Married": "En couple", "Together": "En couple"}).fillna("Seul(e)")

    # --- Segmentation : récence (jours depuis le dernier achat) × dépenses ---
    mediane = df["Depenses_totales"].quantile(0.50)            # la moitié des clients dépense moins
    q3 = df["Depenses_totales"].quantile(0.75)                 # 25 % des clients dépensent plus
    actif = df["Recency"] < RECENCE_ACTIVE
    df["Segment"] = np.select(
        [(df["Depenses_totales"] >= q3) & actif,               # gros clients ET récents
         df["Depenses_totales"] >= mediane,                    # bons clients (pas forcément récents)
         actif],                                               # petits clients mais récents
        ["Champions", "Fort potentiel", "Petits budgets actifs"],
        default="Endormis")                                    # petits clients ET pas venus depuis longtemps
    return df, lignes_avant


def obtenir_donnees():
    """Affiche le choix du fichier dans la barre latérale et renvoie les données préparées.
    Sans fichier choisi, on utilise data/marketing_campagne.csv."""
    st.sidebar.markdown("### 📂 Fichier")
    fichier = st.sidebar.file_uploader("Choisis un fichier CSV ou Excel", type=["csv", "xlsx"])
    if fichier is None:
        st.sidebar.caption("Par défaut : data/marketing_campagne.csv")
        return preparer(FICHIER_DEFAUT.read_bytes(), FICHIER_DEFAUT.name)
    return preparer(fichier.getvalue(), fichier.name)


def donnees_par_defaut():
    """Données du fichier par défaut, sans afficher le choix du fichier (pour l'Accueil)."""
    return preparer(FICHIER_DEFAUT.read_bytes(), FICHIER_DEFAUT.name)[0]
