"""Lecture de content.toml et affichage des images / vidéos."""
import tomllib
from pathlib import Path

import streamlit as st

ROOT = Path(__file__).resolve().parent.parent
VIDEO_EXT = {".mp4", ".webm", ".mov", ".ogg"}


@st.cache_data
def load_content() -> dict:
    path = ROOT / "content.toml"
    if not path.exists():
        return {}
    with path.open("rb") as f:
        return tomllib.load(f)


def _resolve(source: str):
    """Renvoie une URL telle quelle, ou un chemin local existant, sinon None."""
    if not source:
        return None
    if source.startswith(("http://", "https://")):
        return source
    path = ROOT / source
    return str(path) if path.exists() else None


def render_image(source: str, width: int | None = None) -> None:
    src = _resolve(source)
    if src:
        if width:
            st.image(src, width=width)
        else:
            try:
                st.image(src, width="stretch")          # Streamlit récent
            except Exception:
                st.image(src, use_container_width=True)  # versions antérieures


def render_video(source: str) -> None:
    src = _resolve(source)
    if src:
        st.video(src)


def render_media(image: str = "", video: str = "") -> None:
    render_image(image)
    render_video(video)


def is_video(source: str) -> bool:
    return Path(source).suffix.lower() in VIDEO_EXT or "youtu" in source
