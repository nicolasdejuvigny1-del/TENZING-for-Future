"""Client LLM — seul fichier à modifier si l'on change de fournisseur."""
import time

import streamlit as st
from google import genai

RETRIES = 3            # tentatives par modèle
WAIT_SECONDS = 2       # attente initiale, doublée à chaque nouvel essai
BUSY_CODES = ("503", "429", "UNAVAILABLE", "RESOURCE_EXHAUSTED", "overloaded")


class MissingSecret(RuntimeError):
    pass


class ModelBusy(RuntimeError):
    pass


def _secret(key: str, required: bool = True) -> str:
    try:
        value = str(st.secrets[key]).strip()
    except Exception:
        value = ""
    if not value:
        if required:
            raise MissingSecret(f"Le secret {key} est absent")
        return ""
    if not value.isascii() or "COLLEZ" in value.upper():
        raise MissingSecret(
            f"Le secret {key} contient encore le texte d'exemple "
            "ou un caractère accentué : collez la vraie valeur"
        )
    return value


@st.cache_resource
def _client_for(api_key: str) -> genai.Client:
    # Le cache dépend de la clé : changer la clé recrée automatiquement le client.
    return genai.Client(api_key=api_key)


def get_client() -> genai.Client:
    return _client_for(_secret("GEMINI_API_KEY"))


def _is_busy(error: Exception) -> bool:
    return any(code in str(error) for code in BUSY_CODES)


def ask(prompt: str) -> str:
    models = [_secret("GEMINI_MODEL")]
    fallback = _secret("GEMINI_FALLBACK_MODEL", required=False)
    if fallback and fallback not in models:
        models.append(fallback)

    for model in models:
        wait = WAIT_SECONDS
        for _ in range(RETRIES):
            try:
                response = get_client().models.generate_content(
                    model=model, contents=prompt
                )
                return response.text
            except Exception as e:
                if not _is_busy(e):
                    raise          # vraie erreur : on l'affiche
                time.sleep(wait)   # surcharge : on patiente puis on réessaie
                wait *= 2

    raise ModelBusy(
        "Les serveurs de Google sont saturés pour le moment. Réessayez dans quelques minutes."
    )
