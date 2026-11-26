# Risk Radar

Cartographie des risques d'entreprise à partir d'une simple recherche.
Matrice **probabilité × impact business** (1 à 20 chacun, criticité de 1 à 400).

> Outil interne — analyse fondée exclusivement sur des sources publiques.

## Stack
- Python + Streamlit
- Google Gemini (offre gratuite)
- Hébergement : Streamlit Community Cloud

## Lancer en local
```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .streamlit/secrets.toml.example .streamlit/secrets.toml   # puis renseigner la clé
streamlit run app.py
```

## Personnaliser
- **Textes, logo, images, vidéos** : `content.toml`
- **Médias locaux** : `assets/images/` et `assets/videos/`
- **Couleurs** : `.streamlit/config.toml` · **Style** : `ui/theme.py`
- **Grille de cotation et seuils** : `config.py`

## Structure
```
app.py            interface
config.py         échelles, paliers, seuils
content.toml      contenu éditable
core/llm.py       client Gemini
ui/theme.py       style noir et blanc
ui/content.py     chargement des textes et médias
assets/           images et vidéos
```
