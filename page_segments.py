# =====================================================================
#  page_segments.py — Page 3 : segmentation des clients + stratégies marketing
#  Les chiffres sont calculés sur les données : les recommandations s'appuient dessus.
# =====================================================================

import streamlit as st
import pandas as pd
import plotly.express as px
import altair as alt
from config import *                            # couleurs et constantes
from outils import *                            # petites fonctions (bandeau, euros, chiffre_cle…)
from donnees import obtenir_donnees, SEGMENTS, COULEURS_SEGMENTS, EMOJIS_SEGMENTS, RECENCE_ACTIVE


def afficher():
    """Affiche la page Segments & stratégies."""
    bandeau("🎯 Segments & stratégies",
            "Qui sont les clients d'iFood, et quelle action marketing pour chaque groupe ?")

    df, _ = obtenir_donnees()

    # --- Méthode : comment les segments sont construits ---
    mediane = df["Depenses_totales"].quantile(0.50)
    q3 = df["Depenses_totales"].quantile(0.75)
    with st.expander("🧠 Comment les segments sont construits (méthode)"):
        st.markdown(f"""
On croise **2 critères** présents dans le dataset :
- la **récence** (`Recency`) : nombre de jours depuis le dernier achat. Moins de **{RECENCE_ACTIVE} jours** = client actif ;
- les **dépenses totales** sur 2 ans : comparées à la médiane (**{euros(mediane)}**) et au quart des plus gros clients (**{euros(q3)}**).

| Segment | Règle |
|---|---|
| 🏆 Champions | dépense ≥ {euros(q3)} **et** actif |
| 💎 Fort potentiel | dépense ≥ {euros(mediane)} (les autres bons clients) |
| 🛒 Petits budgets actifs | dépense < {euros(mediane)} **mais** actif |
| 😴 Endormis | dépense < {euros(mediane)} **et** inactif |
""")

    # --- Tableau récapitulatif : une ligne par segment ---
    df["Cmp_acceptees"] = df[["AcceptedCmp1", "AcceptedCmp2", "AcceptedCmp3",
                              "AcceptedCmp4", "AcceptedCmp5"]].sum(axis=1)
    resume = df.groupby("Segment").agg(
        Clients=("ID", "count"), Depense=("Depenses_totales", "mean"), CA=("Depenses_totales", "sum"),
        Revenu=("Income", "mean"), Recence=("Recency", "mean"), Enfants=("Enfants", "mean"),
        Reponse=("Response", "mean"), Web=("NumWebPurchases", "mean"), Magasin=("NumStorePurchases", "mean"),
        Visites=("NumWebVisitsMonth", "mean"), Promos=("NumDealsPurchases", "mean"),
    ).reindex(SEGMENTS)                                        # dans l'ordre des segments
    resume["Part_clients"] = resume["Clients"] / resume["Clients"].sum() * 100
    resume["Part_CA"] = resume["CA"] / resume["CA"].sum() * 100
    resume["Reponse"] = resume["Reponse"] * 100
    taux_global = df["Response"].mean() * 100

    # --- Une carte par segment ---
    st.markdown("### 👥 Les 4 segments")
    for colonne, (nom, s) in zip(st.columns(4), resume.iterrows()):
        with colonne.container(border=True):
            st.markdown(f"<div style='text-align:center'><div style='font-size:2.2rem'>{EMOJIS_SEGMENTS[nom]}</div>"
                        f"<div style='font-weight:700;color:{COULEURS_SEGMENTS[nom] if nom != 'Endormis' else 'gray'}'>{nom}</div>"
                        f"<div style='font-size:1.5rem;color:{MARINE};font-weight:700'>{s['Clients']:.0f} clients</div>"
                        f"<div style='color:gray;font-size:0.85rem'>{pourcentage(s['Part_clients'])} des clients · "
                        f"{pourcentage(s['Part_CA'])} du CA</div>"
                        f"<div style='margin-top:6px'>Dépense moy. <b>{euros(s['Depense'])}</b><br>"
                        f"Réponse campagne <b>{pourcentage(s['Reponse'])}</b></div></div>", unsafe_allow_html=True)

    # --- Graphiques ---
    gauche, droite = st.columns(2)
    poids = resume[["Part_clients", "Part_CA"]].reset_index().melt(
        id_vars="Segment", var_name="Mesure", value_name="Part")
    poids["Mesure"] = poids["Mesure"].map({"Part_clients": "% des clients", "Part_CA": "% du chiffre d'affaires"})
    fig = px.bar(poids, x="Segment", y="Part", color="Mesure", barmode="group", text_auto=".0f",
                 color_discrete_sequence=[BLEU_CLAIR, BLEU],
                 title="Poids de chaque segment : clients vs chiffre d'affaires (%)")
    fig.update_layout(xaxis_title=None, yaxis_title=None, legend_title=None, separators=", ")
    gauche.plotly_chart(fig, width="stretch")

    fig = px.bar(resume.reset_index(), x="Segment", y="Reponse", color="Segment", text_auto=".1f",
                 color_discrete_map=COULEURS_SEGMENTS, title="Taux de réponse à la dernière campagne (%)")
    fig.add_hline(y=taux_global, line_dash="dot", line_color="gray",
                  annotation_text=f"moyenne {pourcentage(taux_global)}")
    fig.update_layout(xaxis_title=None, yaxis_title=None, showlegend=False, separators=", ")
    droite.plotly_chart(fig, width="stretch")

    # Nuage : chaque client placé selon sa récence et ses dépenses, coloré par segment
    nuage = alt.Chart(df).mark_circle(size=35, opacity=0.6).encode(
        x=alt.X("Recency:Q", title="Jours depuis le dernier achat"),
        y=alt.Y("Depenses_totales:Q", title="Dépenses totales sur 2 ans (€)"),
        color=alt.Color("Segment:N", sort=SEGMENTS,
                        scale=alt.Scale(domain=SEGMENTS, range=[COULEURS_SEGMENTS[s] for s in SEGMENTS])),
        tooltip=["ID", "Segment", "Recency", alt.Tooltip("Depenses_totales:Q", format=",.0f")]
    ).properties(title="Carte des clients : récence × dépenses (Altair)", height=380)
    st.altair_chart(nuage, width="stretch")

    # Profil détaillé de chaque segment
    st.markdown("#### 🔍 Profil moyen de chaque segment")
    profil = pd.DataFrame({
        "Revenu annuel": resume["Revenu"].map(euros),
        "Jours sans achat": resume["Recence"].round(0).astype(int),
        "Enfants": resume["Enfants"].round(1),
        "Achats web": resume["Web"].round(1),
        "Achats magasin": resume["Magasin"].round(1),
        "Visites du site / mois": resume["Visites"].round(1),
        "Achats en promo": resume["Promos"].round(1),
    })
    st.dataframe(profil, width="stretch")

    # --- Stratégies : une par segment, justifiée par les chiffres ci-dessus ---
    st.markdown("### 🎯 Stratégie marketing par segment")
    c, f, p, e = (resume.loc[s] for s in SEGMENTS)
    strategies = [
        ("Champions", "Fidéliser et faire ambassadeur",
         f"{pourcentage(c['Part_CA'])} du CA avec seulement {pourcentage(c['Part_clients'])} des clients, "
         f"et {pourcentage(c['Reponse'])} de réponse aux campagnes (moyenne : {pourcentage(taux_global)}).",
         ["Programme VIP : avant-premières, livraison offerte, accès à des vins premium",
          "Parrainage : un avantage pour chaque nouveau client amené",
          "Peu de promotions : ils achètent déjà au prix fort"],
         "Taux de rétention, panier moyen"),
        ("Fort potentiel", "Réactiver en priorité",
         f"Le plus gros segment en valeur ({pourcentage(f['Part_CA'])} du CA), mais pas d'achat depuis "
         f"{f['Recence']:.0f} jours en moyenne : c'est le chiffre d'affaires le plus à risque.",
         ["Relance personnalisée (e-mail) sur leurs produits favoris : vin et viande",
          "Offre « retour » limitée dans le temps pour déclencher l'achat",
          "Rappels réguliers (box mensuelle, abonnement)"],
         "Taux de réactivation à 30 jours"),
        ("Petits budgets actifs", "Augmenter le panier",
         f"Clients récents ({p['Recence']:.0f} jours) mais petits paniers ({euros(p['Depense'])}). "
         f"Ce sont surtout des familles ({str(round(p['Enfants'], 1)).replace('.', ',')} enfant en moyenne) qui visitent souvent le site "
         f"({str(round(p['Visites'], 1)).replace('.', ',')} fois par mois).",
         ["Packs famille et menus de la semaine",
          "Ventes croisées sur le site : fruits, poisson, sucreries",
          "Bons de réduction à partir d'un montant d'achat"],
         "Panier moyen, nombre de produits par achat"),
        ("Endormis", "Relancer à petit coût",
         f"Pas d'achat depuis {e['Recence']:.0f} jours et seulement {pourcentage(e['Reponse'])} de réponse : "
         f"les campagnes classiques coûtent plus qu'elles ne rapportent. Mais ils visitent encore le site "
         f"({str(round(e['Visites'], 1)).replace('.', ',')} fois par mois).",
         ["Retargeting web et e-mails automatiques (peu coûteux)",
          "Une seule offre forte de bienvenue-retour",
          "Ne pas les inclure dans les campagnes coûteuses (catalogue)"],
         "Coût par client réactivé"),
    ]
    for gauche_droite, (nom, objectif, pourquoi, actions, kpi) in zip(st.columns(2) * 2, strategies):
        with gauche_droite.container(border=True):
            st.markdown(f"##### {EMOJIS_SEGMENTS[nom]} {nom} → {objectif}")
            st.caption(f"📊 Pourquoi : {pourquoi}")
            st.markdown("\n".join(f"- {a}" for a in actions))
            st.markdown(f"**KPI à suivre :** {kpi}")

    # --- Plan d'action ---
    st.markdown("### 🗺️ Plan d'action : par où commencer ?")
    st.markdown(f"""
1. **💎 Réactiver les « Fort potentiel »** : c'est {pourcentage(f['Part_CA'])} du CA qui s'éloigne.
2. **🏆 Fidéliser les Champions** : peu nombreux mais très rentables et très réceptifs.
3. **🛒 Faire grandir le panier des Petits budgets** : ils sont déjà là, il faut les faire dépenser plus.
4. **😴 Relancer les Endormis à petit coût**, sans y consacrer le gros du budget.

En plus, pour tous : mettre en avant le **vin et la viande** (les ¾ des dépenses) et reprendre le format de la
**dernière campagne**, deux fois plus efficace que les précédentes.
""")
