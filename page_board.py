# =====================================================================
#  page_board.py — Page 2 : le Marketing board (dataset iFood)
#  Import du fichier, nettoyage, filtres, chiffres clés, graphiques, conclusions.
# =====================================================================

import streamlit as st
import pandas as pd
import plotly.express as px
import altair as alt
from config import *                            # couleurs et constantes
from outils import *                            # petites fonctions (bandeau, euros, chiffre_cle…)
from donnees import obtenir_donnees             # chargement + nettoyage du dataset
import plotly.graph_objects as go               # jauge Plotly
import holoviews as hv                          # graphiques HoloViews


def afficher():
    """Affiche la page Marketing board."""
    bandeau("🍽️ Marketing board",
            "Campagne marketing iFood · 2 240 clients d'une enseigne de distribution alimentaire "
            "(magasin, web, catalogue) · montants en euros")

    # --- Présentation d'iFood + illustrations ---
    with st.container(border=True):
        texte, illustration = st.columns([3, 2], vertical_alignment="center")
        with texte:
            st.markdown("#### 🛵 Qui est iFood ?")
            st.write("**iFood** est une entreprise brésilienne de **livraison de repas et de courses** : "
                     "son application met en relation des clients, des restaurants, des commerces et des livreurs. "
                     "Elle a publié ce jeu de données pour un test de recrutement de data analysts. "
                     "Il décrit les clients d'une **enseigne de distribution alimentaire** : leur profil, "
                     "leurs achats par produit et par canal, et leurs réponses à 6 campagnes marketing.")
        with illustration:
            st.markdown("<div style='font-size:3.2rem;text-align:center;line-height:1.6'>"
                        "🍷 🥩 🐟<br>🍎 🍰 🛵</div>", unsafe_allow_html=True)

    # --- Données : fichier choisi (ou fichier par défaut), déjà nettoyé et préparé (voir donnees.py) ---
    df, lignes_avant = obtenir_donnees()

    ensemble = df.copy()                                       # tous les clients, pour comparer

    # --- Filtres (barre latérale) ---
    st.sidebar.markdown("### 🔎 Filtres")

    # Revenu maximum arrondi à 5 000 € au-dessus, pour que le curseur couvre tous les clients
    revenu_plafond = int(ensemble["Income"].max() // 5000 + 1) * 5000

    # Valeurs de départ des filtres (gardées en mémoire par Streamlit dans st.session_state)
    DEFAUTS = {"education": "Tous", "foyer": "Tous", "enfants": "Tous",
               "age": (18, 80), "revenu": (0, revenu_plafond)}
    for cle, valeur in DEFAUTS.items():
        st.session_state.setdefault(cle, valeur)

    def reinitialiser():
        """Remet tous les filtres à leur valeur de départ."""
        for cle, valeur in DEFAUTS.items():
            st.session_state[cle] = valeur

    education = st.sidebar.selectbox("🎓 Niveau d'études", ["Tous"] + sorted(df["Education"].unique()), key="education")
    foyer = st.sidebar.radio("🏠 Situation familiale", ["Tous", "En couple", "Seul(e)"], horizontal=True, key="foyer")
    enfants = st.sidebar.radio("👶 Enfants à la maison", ["Tous", "Sans enfant", "Avec enfant(s)"], key="enfants")
    age_min, age_max = st.sidebar.slider("🎂 Tranche d'âge", 18, 80, key="age")
    revenu_min, revenu_max = st.sidebar.slider("💶 Revenu annuel (€)", 0, revenu_plafond, step=5000,
                                               format="%d €", key="revenu")

    if education != "Tous":
        df = df[df["Education"] == education]
    if foyer != "Tous":
        df = df[df["Foyer"] == foyer]
    if enfants == "Sans enfant":
        df = df[df["Enfants"] == 0]
    elif enfants == "Avec enfant(s)":
        df = df[df["Enfants"] > 0]
    df = df[(df["Age"] >= age_min) & (df["Age"] <= age_max)]
    df = df[(df["Income"] >= revenu_min) & (df["Income"] <= revenu_max)]

    st.sidebar.button("🔄 Réinitialiser les filtres", on_click=reinitialiser)
    st.sidebar.caption(f"{lignes_avant} lignes au départ · **{len(df)} clients sélectionnés**")

    if df.empty:
        st.warning("Aucun client ne correspond à ces filtres. Clique sur « Réinitialiser les filtres ».")
        st.stop()

    # --- Chiffres clés : la sélection comparée à l'ensemble des clients ---
    st.markdown("### 📌 Chiffres clés de la sélection")
    st.caption("Les petites flèches comparent la sélection à l'ensemble des clients.")
    def ecart(valeur, unite):
        """Écart avec l'ensemble, signé et à la française : +1 234 € / -2,5 pts / identique."""
        if round(valeur, 1) == 0:
            return "= ensemble"
        if unite == "€":
            return f"{valeur:+,.0f} € vs ensemble".replace(",", " ")
        return f"{valeur:+.1f} pts vs ensemble".replace(".", ",")

    ecart_revenu = df["Income"].mean() - ensemble["Income"].mean()
    ecart_depense = df["Depenses_totales"].mean() - ensemble["Depenses_totales"].mean()
    ecart_reponse = (df["Response"].mean() - ensemble["Response"].mean()) * 100

    k1, k2, k3, k4 = st.columns(4)
    chiffre_cle(k1, "👥 Clients", f"{len(df):,}".replace(",", " "),
                pourcentage(len(df) / len(ensemble) * 100) + " du total")
    chiffre_cle(k2, "💶 Revenu moyen", euros(df["Income"].mean()), ecart(ecart_revenu, "€"))
    chiffre_cle(k3, "🛒 Dépense moyenne (2 ans)", euros(df["Depenses_totales"].mean()), ecart(ecart_depense, "€"))
    chiffre_cle(k4, "📣 Réponse dernière campagne", pourcentage(df["Response"].mean() * 100),
                ecart(ecart_reponse, "pts"))

    # --- Tableaux préparés pour les graphiques ---
    depenses = df[["MntWines", "MntFruits", "MntMeatProducts",
                   "MntFishProducts", "MntSweetProducts", "MntGoldProds"]].sum().reset_index()
    depenses.columns = ["Produit", "Montant"]
    depenses["Produit"] = ["Vins", "Fruits", "Viande", "Poisson", "Sucreries", "Or"]
    depenses["Icone"] = ["🍷", "🍎", "🥩", "🐟", "🍰", "🥇"]
    depenses["Part"] = depenses["Montant"] / depenses["Montant"].sum() * 100

    canaux = df[["NumWebPurchases", "NumCatalogPurchases",
                 "NumStorePurchases", "NumDealsPurchases"]].sum().reset_index()
    canaux.columns = ["Canal", "Achats"]
    canaux["Canal"] = ["Web", "Catalogue", "Magasin", "Promotions"]

    campagnes = (df[["AcceptedCmp1", "AcceptedCmp2", "AcceptedCmp3",
                     "AcceptedCmp4", "AcceptedCmp5", "Response"]].mean() * 100).reset_index()
    campagnes.columns = ["Campagne", "Taux"]
    campagnes["Campagne"] = ["Campagne 1", "Campagne 2", "Campagne 3", "Campagne 4", "Campagne 5", "Dernière"]

    onglet_ventes, onglet_campagnes, onglet_clients, onglet_donnees = st.tabs(
        ["🛒 Ventes & canaux", "📣 Campagnes", "👥 Profil clients", "🗂️ Données"])

    # --- Onglet 1 : ventes et canaux ---
    with onglet_ventes:
        # Une carte illustrée par produit, du plus vendu au moins vendu
        st.markdown("#### 🧺 Ce que les clients achètent")
        colonnes = st.columns(6)
        for colonne, (_, produit) in zip(colonnes, depenses.sort_values("Montant", ascending=False).iterrows()):
            with colonne.container(border=True):
                st.markdown(f"<div style='text-align:center'>"
                            f"<div style='font-size:2.4rem'>{produit['Icone']}</div>"
                            f"<div style='font-weight:600;color:{MARINE}'>{produit['Produit']}</div>"
                            f"<div style='font-size:1.25rem;color:{BLEU};font-weight:700'>{euros(produit['Montant'])}</div>"
                            f"<div style='color:gray;font-size:0.85rem'>{pourcentage(produit['Part'])} des dépenses</div>"
                            f"</div>", unsafe_allow_html=True)

        gauche, droite = st.columns(2)
        fig = px.bar(depenses.sort_values("Montant", ascending=False), x="Produit", y="Montant",
                     text_auto=".2s", title="Dépenses totales par produit (€) — Plotly",
                     color_discrete_sequence=[BLEU])
        fig.update_layout(yaxis_title=None, xaxis_title=None, separators=", ")
        gauche.plotly_chart(fig, width="stretch")

        fig = px.pie(canaux, names="Canal", values="Achats", hole=0.55,
                     color_discrete_sequence=BLEUS, title="Répartition des achats par canal — Plotly")
        fig.update_layout(separators=", ")
        droite.plotly_chart(fig, width="stretch")

        df["Mois_inscription"] = df["Dt_Customer"].astype(str).str[:7]   # "2012-09-04" -> "2012-09"
        inscriptions = df.groupby("Mois_inscription")["ID"].count().reset_index(name="Nouveaux clients")
        fig = px.area(inscriptions, x="Mois_inscription", y="Nouveaux clients",
                      title="Nouveaux clients par mois — Plotly", color_discrete_sequence=[BLEU_MOYEN])
        fig.update_layout(xaxis_title=None, height=320)
        st.plotly_chart(fig, width="stretch")

    # --- Onglet 2 : campagnes ---
    with onglet_campagnes:
        gauche, droite = st.columns([1, 2])

        # Jauge : taux de réponse de la sélection, avec le taux de l'ensemble en repère
        with gauche:
            jauge = go.Figure(go.Indicator(
                mode="gauge+number",
                value=df["Response"].mean() * 100,
                number={"suffix": " %", "valueformat": ".1f"},
                title={"text": "Taux de réponse<br>dernière campagne"},
                gauge={"axis": {"range": [0, 50]},
                       "bar": {"color": ACCENT},
                       "steps": [{"range": [0, 15], "color": BLEU_PALE},
                                 {"range": [15, 50], "color": "#DEEBF7"}],
                       "threshold": {"line": {"color": BLEU, "width": 4},
                                     "value": ensemble["Response"].mean() * 100}}))
            jauge.update_layout(height=320, margin=dict(t=80, b=10, l=30, r=30), separators=", ")
            st.plotly_chart(jauge, width="stretch")
            st.caption("Trait bleu = taux de l'ensemble des clients (15 %).")

        # La meilleure campagne est mise en avant avec la couleur d'accent
        with droite:
            campagnes["Meilleure"] = campagnes["Taux"] == campagnes["Taux"].max()
            chart = alt.Chart(campagnes).mark_bar(cornerRadiusEnd=4).encode(
                x=alt.X("Taux:Q", title="Taux d'acceptation (%)"),
                y=alt.Y("Campagne:N", sort="-x", title=None),
                color=alt.condition("datum.Meilleure", alt.value(ACCENT), alt.value(BLEU_MOYEN)),
                tooltip=["Campagne", alt.Tooltip("Taux:Q", format=".1f")]
            ).properties(title="Taux d'acceptation par campagne — Altair", height=320)
            st.altair_chart(chart, width="stretch")

        fig = px.histogram(df, x="Income", color="A_repondu", nbins=40, barmode="overlay",
                           color_discrete_map={"Oui": ACCENT, "Non": BLEU_CLAIR},
                           labels={"Income": "Revenu annuel (€)", "A_repondu": "A répondu"},
                           title="Revenus selon la réponse à la dernière campagne — Plotly")
        fig.update_layout(height=340, yaxis_title="Clients", separators=", ")
        st.plotly_chart(fig, width="stretch")

        # Nuage de points : on peut sélectionner une zone à la souris
        selection = alt.selection_interval()
        chart = alt.Chart(df).mark_circle(size=45, opacity=0.7).encode(
            x=alt.X("Income:Q", title="Revenu annuel (€)"),
            y=alt.Y("Depenses_totales:Q", title="Dépenses totales (€)"),
            color=alt.condition(selection,
                                alt.Color("A_repondu:N", title="A répondu",
                                          scale=alt.Scale(domain=["Oui", "Non"], range=[ACCENT, BLEU_CLAIR])),
                                alt.value("lightgray")),
            tooltip=["ID", "Age", "Education", alt.Tooltip("Income:Q", format=",.0f"),
                     alt.Tooltip("Depenses_totales:Q", format=",.0f")]
        ).add_params(selection).properties(
            title="Revenu vs dépenses — sélectionne une zone à la souris (Altair)", height=380)
        st.altair_chart(chart, width="stretch")

    # --- Onglet 3 : profil des clients ---
    with onglet_clients:
        gauche, droite = st.columns(2)
        enfants_moy = df.groupby("Enfants")["Depenses_totales"].mean().reset_index()
        chart = alt.Chart(enfants_moy).mark_bar(color=BLEU, cornerRadiusTopLeft=4, cornerRadiusTopRight=4).encode(
            x=alt.X("Enfants:O", title="Nombre d'enfants", axis=alt.Axis(labelAngle=0)),
            y=alt.Y("Depenses_totales:Q", title="Dépense moyenne (€)"),
            tooltip=["Enfants", alt.Tooltip("Depenses_totales:Q", format=".0f")]
        ).properties(title="Dépense moyenne selon le nombre d'enfants — Altair", height=380)
        gauche.altair_chart(chart, width="stretch")

        with droite:
            etudes = df.groupby("Education")["Depenses_totales"].mean().reset_index()
            barres = hv.Bars(etudes, kdims="Education", vdims="Depenses_totales").opts(
                title="Dépense moyenne selon le niveau d'études — HoloViews",
                ylabel="Dépense moyenne (€)", color=BLEU_MOYEN,
                tools=["hover"], responsive=True, height=380)
            afficher_holoviews(barres)

        points = hv.Scatter(df, kdims="Age", vdims=["Depenses_totales", "Income"]).opts(
            title="Âge vs dépenses totales — HoloViews", ylabel="Dépenses totales (€)",
            size=5, alpha=0.5, color=BLEU, tools=["hover"], responsive=True, height=360)
        afficher_holoviews(points, hauteur=400)

    # --- Onglet 4 : données ---
    with onglet_donnees:
        st.dataframe(df, width="stretch")
        st.caption(f"{df.shape[0]} lignes · {df.shape[1]} colonnes · montants convertis en euros")
        st.download_button("⬇️ Télécharger les données filtrées (CSV)",
                           df.to_csv(index=False, sep=";", decimal=",").encode("utf-8-sig"),
                           "clients_filtres.csv", "text/csv")

    # --- Ce qu'on retient : 4 cartes ---
    st.markdown("### 💡 Ce qu'on retient")
    c1, c2, c3, c4 = st.columns(4)
    with c1.container(border=True):
        st.markdown("**🍷 Vin et viande**")
        st.write("Les trois quarts des dépenses : les produits à mettre en avant.")
    with c2.container(border=True):
        st.markdown("**🏬 Le magasin d'abord**")
        st.write("Premier canal d'achat (39 %), devant le web (27 %).")
    with c3.container(border=True):
        st.markdown("**📣 Dernière campagne**")
        st.write("15 % de réponse : deux fois mieux que les précédentes.")
    with c4.container(border=True):
        st.markdown("**👶 Clients sans enfants**")
        st.write("Ils dépensent environ 2 fois plus : la cible prioritaire.")

    st.markdown(" ")
    if st.button("🎈 Lancer les ballons"):
        st.balloons()
