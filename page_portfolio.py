# =====================================================================
#  page_portfolio.py — Page 1 : mon portfolio (CV interactif)
#  Présentation, boîte à outils, parcours, compétences, projets.
# =====================================================================

import streamlit as st
import pandas as pd
import plotly.express as px
import altair as alt
from config import *                            # couleurs et constantes
from outils import *                            # petites fonctions (bandeau, euros, chiffre_cle…)


def afficher():
    """Affiche la page Portfolio."""
    # Logo de l'Efrei à gauche du bandeau (si le fichier logo_efrei.png est présent)
    col_logo, col_titre = st.columns([1.3, 4.7], vertical_alignment="center")
    with col_logo:
        if LOGO_EFREI.exists():
            st.image(str(LOGO_EFREI), width="stretch")
        else:
            st.markdown(f"<h2 style='text-align:center;color:{BLEU}'>EFREI<br>PARIS</h2>", unsafe_allow_html=True)
    with col_titre:
        bandeau("Hady NAWAZ",
                "Data / BI Analyst en alternance chez SNCF Réseau · Licence Data Marketing & IA (Efrei Paris)<br>"
                "✉️ <a href='mailto:hady.nawaz@efrei.net'>hady.nawaz@efrei.net</a> &nbsp;·&nbsp; "
                "💼 <a href='https://www.linkedin.com/in/hady-nawaz'>linkedin.com/in/hady-nawaz</a>")

    # --- Présentation + chiffres clés ---
    gauche, droite = st.columns([3, 2])
    with gauche:
        st.markdown("### À propos")
        st.write("Étudiant en 3e année de Bachelor Data Marketing & IA à l'Efrei Paris, en alternance "
                 "chez **SNCF Réseau** comme Data / BI Analyst. Curieux et rigoureux, j'aime transformer "
                 "les données en **insights actionnables** pour aider à la prise de décision.")
        st.write("**Mon atout :** un profil hybride, à la fois **data** et **marketing digital**.")
    with droite:
        k1, k2 = st.columns(2)
        chiffre_cle(k1, "Expériences pro", "3", "dont 1 alternance")
        chiffre_cle(k2, "Formations", "3", "dont 1 à l'international")
        k3, k4 = st.columns(2)
        chiffre_cle(k3, "Projets data", "3")
        chiffre_cle(k4, "Plus gros dataset", "90 M", "lignes traitées (Snowflake)")

    # --- Ma boîte à outils : les logos des logiciels que j'utilise ---
    st.markdown("### 🧰 Ma boîte à outils")
    # 1re rangée : les outils data
    o1, o2, o3, o4 = st.columns(4)
    carte_outil(o1, "powerbi.png", "Power BI", "Dashboards, DAX, Power Query · SNCF & Siemens")
    carte_outil(o2, "python.png", "Python", "Pandas, Streamlit, Plotly · ce marketing board")
    carte_outil(o3, "sql.png", "SQL", "Requêtes MySQL & Snowflake · projet santé, Efrei")
    carte_outil(o4, "excel.png", "Excel", "Tableaux, nettoyage de données · ce dataset (.xlsx)")
    # 2e rangée : les outils marketing + la carte « Et aussi » (deux fois plus large)
    o5, o6, o7 = st.columns([1, 1, 2])
    carte_outil(o5, "google_ads.png", "Google Ads", "Campagnes SEA, analyse de marché · Weweb")
    carte_outil(o6, "shopify.png", "Shopify", "Création de boutique en ligne · Weweb")
    carte_outil(o7, "plus.png", "Et aussi",
                "Snowflake · Power Automate · SharePoint · WordPress · Canva · Google Trends")

    onglet_parcours, onglet_competences, onglet_projets = st.tabs(
        ["🧭 Parcours", "🛠️ Compétences", "🚀 Projets"])

    # --- Onglet Parcours : frise + expériences + formations ---
    with onglet_parcours:
        parcours = pd.DataFrame([
            dict(Etape="Bac Général — Lycée Jean Rostand", Debut="2021-09-01", Fin="2024-07-01", Type="Formation"),
            dict(Etape="Bachelor Data Marketing & IA — Efrei", Debut="2024-09-01", Fin="2027-07-01", Type="Formation"),
            dict(Etape="Stage Digital Marketing — Weweb Agency", Debut="2025-05-01", Fin="2025-06-30", Type="Expérience"),
            dict(Etape="Programme international — APU Malaisie", Debut="2026-05-01", Fin="2026-06-30", Type="Formation"),
            dict(Etape="Stage BI Analyst — Siemens Healthineers", Debut="2026-06-01", Fin="2026-07-31", Type="Expérience"),
            dict(Etape="Alternance Data / BI — SNCF Réseau", Debut="2026-09-14", Fin="2027-08-24", Type="Expérience"),
        ])
        fig = px.timeline(parcours, x_start="Debut", x_end="Fin", y="Etape", color="Type",
                          color_discrete_map={"Formation": BLEU, "Expérience": ACCENT},
                          title="Mon parcours (la ligne pointillée = aujourd'hui)")
        fig.update_yaxes(autorange="reversed", title=None)
        fig.add_vline(x=pd.Timestamp.today().timestamp() * 1000, line_dash="dot", line_color="gray")
        fig.update_layout(height=360, legend_title=None)
        st.plotly_chart(fig, width="stretch")

        st.markdown("### Expériences")
        experiences = [
            ("sncf.png", "Data / BI Analyst — Alternance chez SNCF Réseau",
             "Depuis septembre 2026 · Saint-Denis · DIPR, Pôle Performance",
             ["Dashboards **Power BI** sur la performance des projets de régénération ferroviaire",
              "Reporting et suivi des **KPIs**, automatisation avec **Power Automate**",
              "Gestion des accès **SharePoint**, formation des équipes au numérique"]),
            ("siemens.png", "Business Intelligence Analyst — Stage chez Siemens Healthineers",
             "06/2026 – 07/2026 · Courbevoie",
             ["**Audit** de 10+ dashboards Power BI (direction Customer Service)",
              "**Mesures DAX** pour enrichir les tableaux de bord",
              "**Power Query & Snowflake** sur environ 90 millions de lignes"]),
            ("weweb.png", "Digital Marketing Specialist — Stage chez Weweb Agency",
             "05/2025 – 06/2025 · Massy",
             ["Boutiques en ligne **Shopify** et **WordPress**",
              "Analyse de marché avec **Google Ads** et **Google Trends**",
              "Campagnes **SEO / SEA**"]),
        ]
        colonnes = st.columns(3)
        for colonne, (logo, titre, infos, missions) in zip(colonnes, experiences):
            with colonne.container(border=True):
                logo_carte(logo)                       # logo de l'entreprise
                st.markdown(f"##### {titre}")
                st.caption(infos)
                st.markdown("\n".join(f"- {m}" for m in missions))

        st.markdown("### Formations")
        f1, f2, f3 = st.columns(3)
        with f1.container(border=True):
            logo_carte("logo_efrei.png")
            st.markdown("##### 🎓 Bachelor Data Marketing & IA")
            st.caption("Efrei Paris · 2024 – 2027 · Grade de Licence")
            st.write("SQL, Python, Power BI, Business Intelligence, Marketing Digital, IA")
        with f2.container(border=True):
            logo_carte("apu.png")
            st.markdown("##### 🌏 Programme international")
            st.caption("Asia Pacific University, Malaisie · Mai – Juin 2026")
            st.write("Business Intelligence, Digital Ecosystem, AI, Project Management (en anglais)")
        with f3.container(border=True):
            logo_carte("lycee.png")
            st.markdown("##### 📘 Baccalauréat Général")
            st.caption("Lycée Jean Rostand, Villepinte · 2021 – 2024")
            st.write("Spécialités Mathématiques et NSI")

    # --- Onglet Compétences : grille + langues ---
    with onglet_competences:
        usages = {
            "SNCF": ["Power BI", "Power Automate", "SharePoint", "KPIs / Reporting"],
            "Siemens": ["Power BI", "DAX", "Power Query", "Snowflake", "KPIs / Reporting"],
            "Weweb": ["Google Ads", "Google Trends", "SEO / SEA", "Shopify / WordPress"],
            "Projet santé": ["Power BI", "SQL / MySQL"],
            "Efrei": ["Python", "SQL / MySQL", "Power BI", "Streamlit"],
        }
        ordre = ["Power BI", "DAX", "Power Query", "Power Automate", "KPIs / Reporting", "Snowflake",
                 "SQL / MySQL", "Python", "Streamlit", "SharePoint", "Google Ads", "Google Trends",
                 "SEO / SEA", "Shopify / WordPress"]
        # Une case par (compétence, contexte) : "Oui" si l'outil a servi dans ce contexte
        grille = pd.DataFrame([(lieu, outil, "Oui" if outil in usages[lieu] else "Non")
                               for lieu in usages for outil in ordre],
                              columns=["Contexte", "Compétence", "Utilisé"])

        gauche, droite = st.columns([3, 2])
        chart = alt.Chart(grille).mark_rect(stroke="white", strokeWidth=2, cornerRadius=3).encode(
            x=alt.X("Contexte:N", title=None, sort=list(usages.keys()),
                    axis=alt.Axis(labelAngle=0, orient="top", labelOverlap=False)),
            y=alt.Y("Compétence:N", title=None, sort=ordre, axis=alt.Axis(labelLimit=200)),
            color=alt.Color("Utilisé:N", legend=None,
                            scale=alt.Scale(domain=["Oui", "Non"], range=[BLEU_MOYEN, "#EEF3F8"])),
            tooltip=["Compétence", "Contexte", "Utilisé"]
        ).properties(title="Où j'ai utilisé chaque compétence", height=460)
        gauche.altair_chart(chart, width="stretch")

        with droite:
            # Nombre de contextes où chaque compétence a servi
            nb = grille[grille["Utilisé"] == "Oui"].groupby("Compétence").size().reset_index(name="Nombre")
            top = nb.sort_values("Nombre", ascending=False).head(3)
            st.markdown("#### 🏆 Mes compétences les plus utilisées")
            for _, ligne in top.iterrows():
                st.progress(ligne["Nombre"] / 5, text=f"{ligne['Compétence']} — {ligne['Nombre']} contextes sur 5")

            # Niveaux de langue (échelle européenne A1 -> C2)
            echelle = {"A1": 1, "A2": 2, "B1": 3, "B2": 4, "C1": 5, "C2": 6}
            langues = pd.DataFrame({"Langue": ["Français", "Anglais", "Espagnol"], "Niveau": ["C2", "B2", "B1"]})
            langues["Score"] = langues["Niveau"].map(echelle)
            fig = px.bar(langues, x="Score", y="Langue", orientation="h", text="Niveau",
                         title="Langues", range_x=[0, 6.4], color_discrete_sequence=[BLEU_MOYEN])
            fig.update_xaxes(tickvals=list(echelle.values()), ticktext=list(echelle.keys()), title=None)
            fig.update_yaxes(autorange="reversed", title=None)
            fig.update_layout(height=260, margin=dict(t=50, b=10))
            st.plotly_chart(fig, width="stretch")
            st.caption("Français : langue maternelle (affichée au niveau C2).")

            st.markdown("**Soft skills :** autonomie · rigueur · résolution de problèmes · "
                        "adaptabilité · curiosité · travail en équipe")

    # --- Onglet Projets : graphique + cartes ---
    with onglet_projets:
        techno = pd.DataFrame([
            ("Dashboards Customer Service", "Power BI"), ("Dashboards Customer Service", "Snowflake"),
            ("Dashboards Customer Service", "Power Query"),
            ("Projet data santé", "Power BI"), ("Projet data santé", "MySQL"),
            ("Boutique en ligne", "Shopify"), ("Boutique en ligne", "WordPress"), ("Boutique en ligne", "Google Ads"),
            ("Ce marketing board Streamlit", "Python"), ("Ce marketing board Streamlit", "Streamlit"),
            ("Ce marketing board Streamlit", "Plotly / Altair"),
        ], columns=["Projet", "Technologie"])
        techno["Poids"] = 1

        gauche, droite = st.columns([2, 3])
        fig = px.sunburst(techno, path=["Projet", "Technologie"], values="Poids", color="Projet",
                          color_discrete_sequence=[BLEU, BLEU_MOYEN, BLEU_CLAIR, ACCENT],
                          title="Mes projets et leurs technologies")
        fig.update_layout(height=430, margin=dict(t=50, b=10, l=10, r=10))
        gauche.plotly_chart(fig, width="stretch")

        with droite:
            projets = [
                ("📊", "Dashboards Customer Service", "Siemens Healthineers · Power BI · Snowflake",
                 "Restructuration de 10 dashboards (escalades P1, coûts, KPIs) sur ≈ 90 millions de lignes."),
                ("🩺", "Projet data santé", "Power BI · MySQL",
                 "Projet BI autonome : modélisation, analyse et visualisation interactive."),
                ("🛒", "Boutique en ligne", "Weweb Agency · Shopify · WordPress",
                 "Gestion complète d'une boutique, analyse de marché et campagnes Google Ads."),
                ("📈", "Ce marketing board Streamlit", "Python · Streamlit · Plotly · Altair · HoloViews",
                 "Analyse d'un dataset marketing de 2 240 clients (page « Marketing board »)."),
            ]
            for icone, titre, outils, description in projets:
                with st.container(border=True):
                    st.markdown(f"**{icone} {titre}**")
                    st.caption(outils)
                    st.write(description)
