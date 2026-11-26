"""Style noir et blanc, épuré."""
import streamlit as st

CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600&display=swap');

html, body, [class*="css"], .stMarkdown, input, button {
    font-family: 'Inter', sans-serif !important;
}

/* Masque les éléments Streamlit superflus */
#MainMenu, footer, header [data-testid="stToolbar"] { visibility: hidden; }
[data-testid="stDecoration"] { display: none; }

/* Mise en page centrée et aérée */
.block-container { max-width: 880px; padding-top: 4rem; padding-bottom: 4rem; }

/* Titres */
.rr-brand { font-size: 2.4rem; font-weight: 600; letter-spacing: -0.04em; margin: 0; }
.rr-tagline { font-size: 0.95rem; font-weight: 300; color: #555; margin-top: .25rem; }
.rr-rule { border: none; border-top: 1px solid #000; margin: 2rem 0; }
.rr-section-title { font-size: 0.75rem; font-weight: 600; letter-spacing: .12em;
                    text-transform: uppercase; margin-bottom: .5rem; }
.rr-footer { font-size: 0.75rem; color: #888; text-align: center; margin-top: 4rem; }

/* Champ de saisie */
.stTextInput input {
    border: 1px solid #000 !important; border-radius: 0 !important;
    padding: .8rem 1rem !important; font-size: 1rem !important; background: #fff !important;
}

/* Boutons */
.stButton > button {
    background: #000 !important; color: #fff !important;
    border: 1px solid #000 !important; border-radius: 0 !important;
    padding: .8rem 1.5rem !important; font-weight: 600 !important;
    letter-spacing: .05em; width: 100%;
}
.stButton > button:hover { background: #fff !important; color: #000 !important; }
.stButton > button:disabled { background: #ddd !important; border-color: #ddd !important; color: #999 !important; }

/* Messages */
[data-testid="stAlert"] { border-radius: 0; }

/* Médias */
img, video, iframe { border-radius: 0 !important; }
</style>
"""


def apply_theme() -> None:
    st.markdown(CSS, unsafe_allow_html=True)
