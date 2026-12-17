# =====================================================================
#  page_echo.py — Page 3 : Echo, le chatbot
#  D'après le tutoriel Streamlit « Build a basic LLM chat app » (4 modes).
# =====================================================================

import streamlit as st
import pandas as pd
import plotly.express as px
import altair as alt
from config import *                            # couleurs et constantes
from outils import *                            # petites fonctions (bandeau, euros, chiffre_cle…)
import re                                       # chercher des mots-clés
import random                                   # réponses au hasard (étape 2)
import time                                     # effet « machine à écrire »
import unicodedata                              # retirer les accents


def afficher():
    """Affiche la page Echo."""
    # --- Base de connaissances : tout ce qu'Echo sait (tiré du portfolio et du marketing board) ---
    # Chaque thème = des mots-clés (sans accents, en minuscules) + la réponse d'Echo.
    # Les thèmes précis sont placés AVANT les thèmes généraux (en cas d'égalité, le premier gagne).
    BASE = [
        {"mots": ["bonjour", "salut", "hello", "coucou", "hey"],
         "reponse": "Bonjour ! 👋 Je suis **Echo**, l'assistant du portfolio de Hady. "
                    "Pose-moi une question sur son profil, ses compétences, ses expériences, "
                    "ses projets ou le marketing board iFood."},
        {"mots": ["echo", "qui es-tu", "qui es tu", "robot", "burger", "chatbot"],
         "reponse": "Je suis **Echo** 🍔🤖, un robot en forme de burger (le dataset parle de restauration !). "
                    "J'ai été codé en Python avec Streamlit, en suivant le tutoriel *Build a basic LLM chat app*. "
                    "Je réponds uniquement à partir des informations présentes dans cette application."},
        {"mots": ["python", "pandas", "streamlit", "plotly", "altair", "holoviews"],
         "reponse": "**Python chez Hady :**\n"
                    "- **Pandas** pour nettoyer et analyser les données (le marketing board : 2 240 → 2 208 clients après nettoyage)\n"
                    "- **Streamlit** pour créer cette application (portfolio, marketing board et moi, Echo !)\n"
                    "- **Plotly, Altair et HoloViews** pour les graphiques interactifs\n\n"
                    "Il a appris Python à l'**Efrei** et l'utilise dans ses projets de cours."},
        {"mots": ["power bi", "powerbi", "dax", "power query"],
         "reponse": "**Power BI** est l'outil phare de Hady, utilisé dans 4 contextes sur 5 :\n"
                    "- **SNCF Réseau** : dashboards sur la performance des projets de régénération ferroviaire\n"
                    "- **Siemens Healthineers** : audit de 10+ dashboards, mesures **DAX**, **Power Query** et Snowflake (≈ 90 millions de lignes)\n"
                    "- **Projet data santé** : modélisation et visualisation avec MySQL\n"
                    "- **Efrei** : projets de cours"},
        # --- Thèmes sur les visuels du marketing board (placés avant les thèmes généraux) ---
        {"mots": ["visuel", "graphique", "graphe", "chart", "liste des"],
         "reponse": "**Les visuels du marketing board (page 📈 Marketing board) :**\n"
                    "- **Ventes & canaux** : cartes produits, dépenses par produit (Plotly), répartition par canal (donut), nouveaux clients par mois\n"
                    "- **Campagnes** : jauge du taux de réponse, taux d'acceptation par campagne (Altair), revenus selon la réponse, nuage revenu vs dépenses\n"
                    "- **Profil clients** : dépense selon le nombre d'enfants (Altair), selon le niveau d'études et selon l'âge (HoloViews)\n\n"
                    "Demande-moi ce que montre l'un d'eux !"},
        {"mots": ["jauge", "compteur"],
         "reponse": "**La jauge** (onglet Campagnes) affiche le taux de réponse à la dernière campagne pour **ta sélection**. "
                    "Le trait repère la moyenne de l'ensemble des clients (**15 %**) : si l'aiguille le dépasse, "
                    "le groupe filtré répond mieux que la moyenne."},
        {"mots": ["nuage", "revenu vs", "revenu et", "lien entre", "correl", "relation"],
         "reponse": "**Le nuage « Revenu vs dépenses »** (Altair) montre un lien très fort : plus le revenu est élevé, "
                    "plus le client dépense (corrélation de **0,79**). Les clients qui ont répondu à la dernière campagne "
                    "sont colorés différemment : on peut sélectionner une zone à la souris pour zoomer sur un groupe."},
        {"mots": ["histogramme", "qui repond", "repondu", "repondent", "repondant"],
         "reponse": "**Revenus selon la réponse à la dernière campagne :** les clients qui ont répondu gagnent en moyenne "
                    "**53 700 €** par an, contre **45 100 €** pour les autres, et dépensent presque **2 fois plus** "
                    "(881 € contre 482 €). La campagne a donc surtout séduit des clients aisés."},
        {"mots": ["nouveaux clients", "inscription", "par mois", "evolution", "croissance", "acquisition"],
         "reponse": "**Nouveaux clients par mois :** de juillet 2012 à juin 2014, l'enseigne a recruté environ **90 clients par mois**, "
                    "avec un pic en **août 2012** (117). Le rythme est ensuite resté stable : pas de forte croissance ni de chute."},
        {"mots": ["selon l'age", "l'age", "age des clients", "age vs", "plus ages", "jeunes", "seniors"],
         "reponse": "**Âge vs dépenses (HoloViews) :** les clients ont de **18 à 74 ans** (45 ans en moyenne). "
                    "L'âge joue peu sur les dépenses (corrélation de 0,12) : c'est surtout le **revenu** et les **enfants** qui font la différence."},
        {"mots": ["niveau d'etude", "education", "doctorat", "phd", "diplomes"],
         "reponse": "**Dépense moyenne selon le niveau d'études (HoloViews) :** doctorat **603 €**, licence 555 €, master 543 €, "
                    "2e cycle 446 €, niveau basique seulement **73 €**. Plus le diplôme est élevé, plus le client dépense."},
        {"mots": ["donut", "camembert", "repartition par canal"],
         "reponse": "**Le donut des canaux** montre la répartition des achats : magasin **39 %**, web **27 %**, "
                    "catalogue 18 %, promotions 16 %."},
        # --- Thèmes sur la segmentation (page 🎯 Segments & stratégies) ---
        {"mots": ["segment", "groupe", "champion", "endormi", "fort potentiel", "petits budgets", "petit budget",
                  "reactiver", "fideliser", "rapporte"],
         "reponse": "**Les 4 segments de clients** (page 🎯 Segments & stratégies), construits avec la récence "
                    "(jours depuis le dernier achat) et les dépenses :\n"
                    "- 🏆 **Champions** (269 clients) : gros clients récents, **30 % du CA**, **39 %** de réponse → *fidéliser*\n"
                    "- 💎 **Fort potentiel** (837) : **61 % du CA** mais pas d'achat depuis 58 jours → *réactiver en priorité*\n"
                    "- 🛒 **Petits budgets actifs** (566) : récents mais petits paniers (99 €), surtout des familles → *augmenter le panier*\n"
                    "- 😴 **Endormis** (536) : 75 jours sans achat, 4 % de réponse → *relancer à petit coût*"},
        {"mots": ["sql", "mysql", "snowflake", "base de donnees"],
         "reponse": "**SQL chez Hady :** MySQL pour son projet data santé et à l'Efrei, "
                    "et **Snowflake** chez Siemens Healthineers, où il a traité environ **90 millions de lignes**."},
        {"mots": ["sncf", "alternance", "alternant"],
         "reponse": "**Data / BI Analyst en alternance chez SNCF Réseau** (depuis septembre 2026, Saint-Denis)\n"
                    "DIPR, Pôle Performance :\n"
                    "- Dashboards **Power BI** sur la performance des projets de régénération ferroviaire\n"
                    "- Reporting et suivi des **KPIs**, automatisation avec **Power Automate**\n"
                    "- Gestion des accès **SharePoint** et formation des équipes au numérique"},
        {"mots": ["siemens", "healthineers"],
         "reponse": "**Business Intelligence Analyst, stage chez Siemens Healthineers** (juin – juillet 2026, Courbevoie)\n"
                    "- Audit de **10+ dashboards Power BI** (direction Customer Service)\n"
                    "- Mesures **DAX** pour enrichir les tableaux de bord\n"
                    "- **Power Query & Snowflake** sur environ 90 millions de lignes"},
        {"mots": ["weweb", "shopify", "wordpress", "google ads", "seo", "sea"],
         "reponse": "**Digital Marketing Specialist, stage chez Weweb Agency** (mai – juin 2025, Massy)\n"
                    "- Boutiques en ligne **Shopify** et **WordPress**\n"
                    "- Analyse de marché avec **Google Ads** et **Google Trends**\n"
                    "- Campagnes **SEO / SEA**"},
        {"mots": ["experience", "stage", "parcours pro", "travail", "emploi", "entreprise"],
         "reponse": "Hady a **3 expériences professionnelles** :\n"
                    "1. 🚆 **SNCF Réseau** : Data / BI Analyst en alternance (depuis 09/2026)\n"
                    "2. 🏥 **Siemens Healthineers** : stage BI Analyst (06 – 07/2026)\n"
                    "3. 🛍️ **Weweb Agency** : stage Digital Marketing (05 – 06/2025)\n\n"
                    "Demande-moi le nom d'une entreprise pour avoir le détail des missions."},
        {"mots": ["formation", "etud", "ecole", "cursus", "universite", "efrei", "diplome", "bachelor", "licence",
                  "apu", "malaisie", "international", "bac", "lycee"],
         "reponse": "**Formations de Hady :**\n"
                    "- 🎓 **Bachelor Data Marketing & IA**, Efrei Paris (2024 – 2027, grade de Licence) : "
                    "SQL, Python, Power BI, BI, marketing digital, IA\n"
                    "- 🌏 **Programme international**, Asia Pacific University, Malaisie (mai – juin 2026) : "
                    "BI, Digital Ecosystem, AI, Project Management, en anglais\n"
                    "- 📘 **Baccalauréat Général**, lycée Jean Rostand, Villepinte (2021 – 2024) : spécialités Maths et NSI"},
        {"mots": ["langue", "anglais", "espagnol", "francais"],
         "reponse": "**Langues :** Français (langue maternelle) · Anglais **B2** · Espagnol **B1**. "
                    "Son programme en Malaisie s'est déroulé entièrement en anglais."},
        {"mots": ["soft skill", "qualite", "personnalite", "savoir-etre", "atout"],
         "reponse": "**Soft skills :** autonomie, rigueur, résolution de problèmes, adaptabilité, curiosité, travail en équipe.\n\n"
                    "**Son atout :** un profil hybride, à la fois **data** et **marketing digital**."},
        {"mots": ["projet", "realisation", "portfolio"],
         "reponse": "**Les 4 projets de Hady :**\n"
                    "- 📊 **Dashboards Customer Service** (Siemens) : 10 dashboards restructurés, ≈ 90 M de lignes · Power BI, Snowflake\n"
                    "- 🩺 **Projet data santé** : projet BI autonome · Power BI, MySQL\n"
                    "- 🛒 **Boutique en ligne** (Weweb) : boutique, analyse de marché, Google Ads · Shopify, WordPress\n"
                    "- 📈 **Ce marketing board Streamlit** : analyse marketing de 2 240 clients · Python, Plotly, Altair, HoloViews"},
        {"mots": ["competence", "outil", "logiciel", "technique", "technologie", "stack", "sait faire"],
         "reponse": "**Compétences techniques de Hady :**\n"
                    "- **Data / BI** : Power BI (DAX, Power Query), SQL / MySQL, Snowflake, Excel, KPIs et reporting\n"
                    "- **Programmation** : Python (Pandas, Streamlit, Plotly)\n"
                    "- **Automatisation** : Power Automate, SharePoint\n"
                    "- **Marketing digital** : Google Ads, Google Trends, SEO / SEA, Shopify, WordPress, Canva\n\n"
                    "Sa compétence la plus utilisée : **Power BI**."},
        {"mots": ["contact", "mail", "email", "linkedin", "joindre", "contacter", "recruter"],
         "reponse": "**Contacter Hady :**\n"
                    "- ✉️ hady.nawaz@efrei.net\n"
                    "- 💼 [linkedin.com/in/hady-nawaz](https://www.linkedin.com/in/hady-nawaz)"},
        {"mots": ["strategie", "recommand", "conseil", "ameliorer", "action", "que faire", "plan"],
         "reponse": "**Stratégies recommandées, segment par segment :**\n"
                    "1. 💎 **Fort potentiel → réactiver en priorité** : 61 % du CA s'éloigne. Relances e-mail sur le vin et la viande, offre « retour » limitée.\n"
                    "2. 🏆 **Champions → fidéliser** : programme VIP, parrainage, peu de promotions (39 % de réponse aux campagnes).\n"
                    "3. 🛒 **Petits budgets actifs → augmenter le panier** : packs famille, ventes croisées sur le site.\n"
                    "4. 😴 **Endormis → relancer à petit coût** : retargeting web et e-mails automatiques.\n\n"
                    "Pour tous : mettre en avant le **vin et la viande** (¾ des dépenses), garder le **magasin** au centre "
                    "(39 % des achats) et reprendre le format de la **dernière campagne** (15 % de réponse)."},
        {"mots": ["vin", "viande", "produit", "poisson", "fruit", "sucrerie", "categorie"],
         "reponse": "**Répartition des dépenses par produit :** vins **50 %**, viande **28 %**, or 7 %, poisson 6 %, "
                    "sucreries 5 %, fruits 4 %. Le vin et la viande représentent donc les trois quarts des dépenses."},
        {"mots": ["canal", "canaux", "magasin", "web", "catalogue", "internet", "en ligne"],
         "reponse": "**Achats par canal :** magasin **39 %**, web **27 %**, catalogue 18 %, promotions 16 %. "
                    "Le magasin reste le premier canal d'achat."},
        {"mots": ["campagne", "taux de reponse", "reponse", "acceptation"],
         "reponse": "**Campagnes marketing :** les 5 premières ont convaincu entre **1 et 7 %** des clients. "
                    "La **dernière campagne** atteint **15 %** de réponse, soit deux fois mieux. "
                    "La jauge de l'onglet « Campagnes » compare ta sélection à l'ensemble des clients."},
        {"mots": ["enfant", "famille", "foyer", "cible", "profil client"],
         "reponse": "**Profil des clients :** ceux **sans enfants** dépensent en moyenne **985 €**, contre 425 € avec un enfant "
                    "et environ 220 € avec deux. Les plus diplômés dépensent aussi plus (603 € pour un doctorat, 73 € pour un niveau basique). "
                    "Les clients sans enfants sont donc la **cible prioritaire**."},
        {"mots": ["conclusion", "resultat", "retenir", "retient", "analyse", "insight", "enseignement"],
         "reponse": "**Les 4 conclusions de l'analyse marketing :**\n"
                    "1. 🍷 Le **vin et la viande** font les trois quarts des dépenses.\n"
                    "2. 🏬 Le **magasin** est le premier canal d'achat (39 %), devant le web (27 %).\n"
                    "3. 📣 La **dernière campagne** a obtenu 15 % de réponse, deux fois mieux que les précédentes.\n"
                    "4. 👶 Les clients **sans enfants** dépensent environ 2 fois plus : c'est la cible prioritaire."},
        {"mots": ["kpi", "chiffre", "revenu", "depense moyenne", "moyenne", "age moyen", "quel age"],
         "reponse": "**Chiffres clés (2 208 clients) :** revenu moyen **46 370 €** par an, dépense moyenne **542 €** sur 2 ans, "
                    "taux de réponse à la dernière campagne **15 %**, âge moyen **45 ans**. "
                    "Les filtres du marketing board permettent de comparer n'importe quel groupe à l'ensemble."},
        {"mots": ["dashboard", "board", "filtre", "utiliser", "onglet", "naviguer"],
         "reponse": "**Utiliser le marketing board :**\n"
                    "1. Va sur la page **📈 Marketing board** (menu à gauche).\n"
                    "2. Charge le fichier `marketing_campagne.csv` (ou `.xlsx`) dans la barre latérale.\n"
                    "3. Filtre par niveau d'études, situation, enfants, âge et revenu.\n"
                    "4. Parcours les onglets : Ventes & canaux, Campagnes, Profil clients, Données.\n\n"
                    "Les chiffres clés se comparent automatiquement à l'ensemble des clients."},
        {"mots": ["ifood", "dataset", "donnee", "fichier", "csv", "nettoy", "source"],
         "reponse": "**Le dataset iFood :** iFood est une entreprise brésilienne de livraison de repas et de courses. "
                    "Le fichier décrit **2 240 clients** d'une enseigne de distribution alimentaire (juillet 2012 – juin 2014) : "
                    "profil, achats par produit et par canal, réponses à 6 campagnes.\n\n"
                    "**Nettoyage :** revenus manquants ou aberrants retirés, années de naissance impossibles et "
                    "situations absurdes supprimées → **2 208 clients**. Montants convertis de dollars en **euros**."},
        {"mots": ["qui", "profil", "presente", "hady", "nawaz", "parle-moi", "parle moi"],
         "reponse": "**Hady Nawaz** est étudiant en 3e année de **Bachelor Data Marketing & IA** à l'Efrei Paris, "
                    "en alternance chez **SNCF Réseau** comme **Data / BI Analyst**.\n\n"
                    "Curieux et rigoureux, il transforme les données en **insights actionnables**. "
                    "Son atout : un profil hybride **data + marketing digital**."},
    ]

    def sans_accents(texte):
        """Met en minuscules et retire les accents : 'Compétences' -> 'competences'."""
        texte = unicodedata.normalize("NFD", texte.lower())
        return "".join(c for c in texte if unicodedata.category(c) != "Mn")

    def reponse_locale(question):
        """Trouve le thème qui a le plus de mots-clés en commun avec la question."""
        q = sans_accents(question)
        scores = [sum(1 for mot in theme["mots"] if re.search(r"\b" + re.escape(mot), q)) for theme in BASE]
        meilleur = max(scores)
        if meilleur == 0:
            return ("Je n'ai pas cette information dans le portfolio 🤔. Je peux te parler du **profil** de Hady, "
                    "de ses **compétences**, **expériences**, **formations**, **projets**, du **dataset iFood**, "
                    "des **conclusions** de l'analyse ou des **recommandations** marketing.")
        return BASE[scores.index(meilleur)]["reponse"]

    def response_generator():
        """Étape 2 du tutoriel : choisit une réponse AU HASARD et l'envoie mot par mot."""
        response = random.choice([
            "Bonjour ! Comment puis-je t'aider ?",
            "Salut ! Une question sur le portfolio de Hady ?",
            "Tu as besoin d'aide sur quelque chose ?",
        ])
        for word in response.split():
            yield word + " "
            time.sleep(0.05)

    def ecrire_petit_a_petit(texte):
        """Générateur : renvoie la réponse mot par mot (effet « machine à écrire » du tutoriel)."""
        for morceau in re.split(r"(\s+)", texte):
            yield morceau
            time.sleep(0.02)

    def cle_openai():
        """Renvoie la clé OpenAI si elle est dans .streamlit/secrets.toml, sinon None."""
        try:
            return st.secrets["OPENAI_API_KEY"]
        except Exception:
            return None

    # --- Étape 3 du tutoriel : le modèle OpenAI est gardé dans st.session_state ---
    if "openai_model" not in st.session_state:
        st.session_state["openai_model"] = "gpt-4o-mini"

    # Client OpenAI : créé seulement si une clé est présente dans .streamlit/secrets.toml
    client = None
    if cle_openai():
        try:
            from openai import OpenAI
            client = OpenAI(api_key=cle_openai())
        except ImportError:
            client = None          # la bibliothèque openai n'est pas installée

    # Consignes données à GPT : répondre seulement avec la base de connaissances
    CONSIGNES_GPT = ("Tu es Echo, un robot en forme de burger, assistant du portfolio Streamlit de Hady Nawaz. "
                     "Réponds en français, de façon courte et claire, en markdown. "
                     "Utilise UNIQUEMENT les informations ci-dessous. Si la réponse n'y est pas, dis-le "
                     "simplement et propose un sujet que tu connais. N'invente jamais de chiffre.\n\n"
                     + "\n\n".join(theme["reponse"] for theme in BASE))

    # --- En-tête de la page : illustration + présentation + exemples de questions ---
    bandeau("💬 Echo, le chatbot du portfolio",
            "Pose tes questions sur mon profil, mes projets et l'analyse marketing iFood")

    col_robot, col_texte = st.columns([1, 3], vertical_alignment="center")
    with col_robot:
        if ECHO.exists():
            st.image(str(ECHO), width=210)
    with col_texte:
        st.markdown("#### Salut, moi c'est Echo ! 🍔")
        st.write("Je suis un petit robot burger (le dataset parle de restauration). "
                 "Je connais tout ce qui se trouve dans cette application : le CV de Hady, "
                 "ses compétences, ses expériences, ses projets, le marketing board, les segments et les stratégies.")
        # Choix du mode : les 3 étapes du tutoriel + le mode intelligent (par défaut)
        modes = ["🧠 Intelligent (mots-clés)", "🔁 Écho (étape 1)", "🎲 Réponses aléatoires (étape 2)",
                 "🤖 GPT (étape 3)"]
        mode = st.radio("Mode de réponse", modes, horizontal=True,
                        help="Les étapes 1, 2 et 3 reprennent le tutoriel Streamlit « Build a basic LLM chat app ».")
        if mode == modes[3] and not client:
            st.caption("⚠️ Aucune clé OpenAI trouvée : Echo répondra en mode intelligent. "
                       "Ajoute OPENAI_API_KEY dans .streamlit/secrets.toml pour activer GPT.")

    # --- FAQ : questions toutes prêtes, rangées par thème (un clic = la question est posée) ---
    st.markdown("#### ❓ Questions fréquentes")
    faq = {
        "👤 Profil & CV": ["Quelles sont les compétences Python de Hady ?", "Quels projets data a-t-il réalisés ?",
                          "Il a fait quoi chez SNCF ?", "Quelles langues parle-t-il ?",
                          "Où a-t-il étudié ?", "Comment le contacter ?"],
        "🍔 Dataset iFood": ["C'est quoi le dataset iFood ?", "Quels sont les chiffres clés ?",
                            "Quels produits se vendent le plus ?", "Quel est le canal d'achat préféré ?",
                            "Quelles sont les conclusions de l'analyse marketing ?",
                            "Comment les données ont-elles été nettoyées ?"],
        "🎯 Stratégies": ["Quels sont les segments de clients ?", "Quel segment rapporte le plus ?",
                         "Quelles stratégies marketing recommandes-tu ?", "Comment réactiver les clients endormis ?",
                         "Que faire pour les Champions ?", "Par où commencer le plan d'action ?"],
        "📊 Visuels": ["Quels graphiques contient le marketing board ?", "Que montre la jauge ?",
                      "Que montre le nuage revenu vs dépenses ?", "Qui a répondu à la dernière campagne ?",
                      "Comment évoluent les nouveaux clients par mois ?",
                      "Les clients dépensent-ils plus selon leur niveau d'études ?"],
    }
    for onglet, (theme, questions) in zip(st.tabs(list(faq.keys())), faq.items()):
        with onglet:
            g, d = st.columns(2)
            for i, q in enumerate(questions):
                (g if i % 2 == 0 else d).button(q, key=f"faq_{theme}_{i}", width="stretch",
                                               on_click=st.session_state.update, kwargs={"question_bouton": q})

    st.divider()

    # --- Historique de la conversation (gardé dans st.session_state, comme dans le tutoriel) ---
    if "messages" not in st.session_state:
        st.session_state.messages = [{"role": "assistant",
                                      "content": "Bonjour ! 👋 Je suis **Echo**. Que veux-tu savoir sur Hady ?"}]

    avatar_echo = str(ECHO) if ECHO.exists() else "🍔"
    for message in st.session_state.messages:
        avatar = avatar_echo if message["role"] == "assistant" else "🧑‍💻"
        with st.chat_message(message["role"], avatar=avatar):
            st.markdown(message["content"])

    # --- Nouvelle question : tapée dans la zone de saisie OU choisie avec un bouton ---
    question = st.chat_input("Pose ta question à Echo…")
    if not question:
        question = st.session_state.pop("question_bouton", None)

    if question:
        st.session_state.messages.append({"role": "user", "content": question})
        with st.chat_message("user", avatar="🧑‍💻"):
            st.markdown(question)

        with st.chat_message("assistant", avatar=avatar_echo):
            if mode == modes[1]:
                # Étape 1 : le bot répète la question
                reponse = f"Echo: {question}"
                st.markdown(reponse)
            elif mode == modes[2]:
                # Étape 2 : réponse au hasard, affichée mot par mot
                reponse = st.write_stream(response_generator())
            elif mode == modes[3] and client:
                # Étape 3 : GPT, avec l'historique de la conversation
                try:
                    flux = client.chat.completions.create(
                        model=st.session_state["openai_model"],
                        messages=[{"role": "system", "content": CONSIGNES_GPT}]
                                 + [{"role": m["role"], "content": m["content"]} for m in st.session_state.messages],
                        stream=True,
                    )
                    reponse = st.write_stream(flux)
                except Exception:
                    # Problème de clé ou de connexion : on bascule sur le mode local
                    reponse = st.write_stream(ecrire_petit_a_petit(reponse_locale(question)))
            else:
                reponse = st.write_stream(ecrire_petit_a_petit(reponse_locale(question)))
        st.session_state.messages.append({"role": "assistant", "content": reponse})

    # Bouton pour effacer la conversation
    if len(st.session_state.messages) > 1:
        if st.sidebar.button("🧹 Nouvelle conversation"):
            del st.session_state.messages
            st.rerun()
