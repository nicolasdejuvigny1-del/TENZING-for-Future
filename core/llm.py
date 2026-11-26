"""Client LLM — seul fichier à modifier si l'on change de fournisseur."""
import streamlit as st
from google import genai


class MissingSecret(RuntimeError):
    pass


def _secret(key: str) -> str:
    try:
        value = st.secrets[key]
    except Exception:
        value = ""
    if not value:
        raise MissingSecret(f"Secret manquant : {key}")
    return value


@st.cache_resource
def get_client() -> genai.Client:
    return genai.Client(api_key=_secret("GEMINI_API_KEY"))


def ask(prompt: str) -> str:
    response = get_client().models.generate_content(
        model=_secret("GEMINI_MODEL"),
        contents=prompt,
    )
    return response.text
