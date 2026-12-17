# Portfolio + Marketing board — Hady NAWAZ
Licence Data Marketing & IA — Efrei Paris · Module « IA pour le marketing »

Application Streamlit en 5 pages, dans l'ordre du parcours :
1. **Accueil** : présentation, chiffres clés et plan de l'application.
2. **Marketing board** : analyse du dataset iFood (2 240 clients) — nettoyage, filtres, chiffres clés, graphiques Plotly / Altair / HoloViews, conclusions.
3. **Segments & stratégies** : 4 segments clients (récence × dépenses) et une stratégie marketing justifiée par segment.
4. **Portfolio** : mon CV interactif (parcours, compétences, projets).
5. **Echo** : chatbot construit d'après le tutoriel Streamlit « Build a basic LLM chat app ».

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
├── data/               ← le dataset (CSV et Excel)
├── images/             ← logos et illustration d'Echo
├── requirements.txt    ← bibliothèques à installer
└── README.md
```

## Lancer l'application
```
python -m pip install -r requirements.txt
python -m streamlit run app.py
```
Le dataset `data/marketing_campagne.csv` est chargé automatiquement ; on peut aussi choisir un autre fichier (CSV ou Excel) dans la barre latérale.

Remarques : les graphiques HoloViews ont besoin d'une connexion internet. Le mode GPT du chatbot nécessite `pip install openai` et une clé dans `.streamlit/secrets.toml` (`OPENAI_API_KEY = "..."`).
