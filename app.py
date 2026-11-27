import streamlit as st

from core.llm import MissingSecret, ModelBusy, ask
from ui.content import load_content, render_image, render_media
from ui.theme import apply_theme

content = load_content()
brand = content.get("brand", {})
hero = content.get("hero", {})
search = content.get("search", {})

st.set_page_config(page_title=brand.get("name", "Risk Radar"), layout="centered")
apply_theme()

# ── En-tête ──────────────────────────────────────────────────────────
if brand.get("logo"):
    render_image(brand["logo"], width=56)
st.markdown(f'<p class="rr-brand">{brand.get("name", "Risk Radar")}</p>', unsafe_allow_html=True)
st.markdown(f'<p class="rr-tagline">{brand.get("tagline", "")}</p>', unsafe_allow_html=True)

render_media(hero.get("image", ""), hero.get("video", ""))
st.markdown('<hr class="rr-rule">', unsafe_allow_html=True)

# ── Recherche ────────────────────────────────────────────────────────
col_input, col_btn = st.columns([4, 1], vertical_alignment="bottom")
with col_input:
    company = st.text_input(
        "Entreprise",
        placeholder=search.get("placeholder", "Nom de l'entreprise"),
        label_visibility="collapsed",
    )
with col_btn:
    run = st.button(search.get("button", "Analyser"), disabled=not company.strip())

# ── Résultat (étape 1 : test de connexion IA) ───────────────────────
if run:
    with st.spinner(""):
        try:
            answer = ask(
                f"En 3 phrases sobres, présente l'entreprise {company} : "
                "activité, secteur, taille approximative."
            )
            st.markdown('<p class="rr-section-title">Aperçu</p>', unsafe_allow_html=True)
            st.write(answer)
        except MissingSecret as e:
            st.error(f"{e}. Ajoutez-le dans les secrets Streamlit.")
        except ModelBusy as e:
            st.warning(str(e))
        except Exception as e:
            st.error(f"Erreur de l'IA : {e}")

# ── Sections libres (content.toml) ───────────────────────────────────
for section in content.get("sections", []):
    st.markdown('<hr class="rr-rule">', unsafe_allow_html=True)
    if section.get("title"):
        st.markdown(f'<p class="rr-section-title">{section["title"]}</p>', unsafe_allow_html=True)
    if section.get("text"):
        st.write(section["text"])
    render_media(section.get("image", ""), section.get("video", ""))

# ── Pied de page ─────────────────────────────────────────────────────
footer = content.get("footer", {}).get("text", "")
if footer:
    st.markdown(f'<p class="rr-footer">{footer}</p>', unsafe_allow_html=True)
