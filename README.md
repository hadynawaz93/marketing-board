# Portfolio + Marketing board — Hady NAWAZ
Licence Data Marketing & IA — Efrei Paris

**Module :** LLMs & IA au service du marketing · **Enseignant :** Mano Joseph Mathew

🔗 **Application en ligne :** https://hady-marketing-board.streamlit.app
🔗 **Code sur GitHub :** https://github.com/hadynawaz93/marketing-board

## Ce que fait l'application
Application Streamlit en 5 pages, qui répond aux 4 exigences du projet :

| Exigence | Où dans l'application |
|---|---|
| 1. Portfolio personnel | 🏠 **Accueil** et 👤 **Portfolio** : parcours, compétences, projets (CV interactif) |
| 2. Analyse de données marketing | 📈 **Marketing board** : nettoyage et analyse du dataset iFood (2 240 clients) avec pandas |
| 3. Dashboard interactif | 📈 **Marketing board** : filtres, chiffres clés comparés à l'ensemble, graphiques Plotly / Altair / HoloViews · 🎯 **Segments & stratégies** : 4 segments clients et une stratégie justifiée par segment |
| 4. Intégration de l'IA / des LLMs | 💬 **Echo**, chatbot construit d'après le tutoriel Streamlit « Build a basic LLM chat app » : il répond aux questions sur le portfolio, l'analyse et les stratégies. Mode GPT (API OpenAI) si une clé est fournie, sinon mode intelligent par mots-clés, sans clé |

## Installer et lancer
Python 3.10 ou plus récent.
```
cd marketing_board
python -m pip install -r requirements.txt
python -m streamlit run app.py
```
L'application s'ouvre dans le navigateur. Le dataset `data/marketing_campagne.csv` est chargé automatiquement ; on peut aussi choisir un autre fichier (CSV ou Excel) dans la barre latérale.

**Mode GPT du chatbot (facultatif) :** créer le fichier `.streamlit/secrets.toml` contenant `OPENAI_API_KEY = "votre-clé"`, puis choisir le mode « GPT » sur la page Echo. Sans clé, Echo fonctionne en mode intelligent.

Remarque : les graphiques HoloViews et les polices ont besoin d'une connexion internet.

## Organisation du dossier
```
marketing_board/
├── app.py              ← fichier principal (menu + appel des pages)
├── config.py           ← couleurs, constantes, thème CSS
├── outils.py           ← petites fonctions réutilisables
├── donnees.py          ← chargement, nettoyage et segmentation du dataset
├── page_accueil.py     ← page 1 : accueil
├── page_board.py       ← page 2 : Marketing board
├── page_segments.py    ← page 3 : segments et stratégies
├── page_portfolio.py   ← page 4 : portfolio
├── page_echo.py        ← page 5 : chatbot Echo
├── data/               ← le dataset iFood (CSV et Excel)
├── images/             ← logos et illustration d'Echo
├── .streamlit/config.toml ← force le thème clair
├── requirements.txt    ← bibliothèques à installer
└── README.md
```

## Le dataset
Dataset marketing publié par iFood (entreprise brésilienne de livraison) : 2 240 clients d'une enseigne alimentaire, avec leur profil, leurs achats par produit et par canal, et leurs réponses à 6 campagnes. Après nettoyage : 2 208 clients. Montants convertis en euros.
