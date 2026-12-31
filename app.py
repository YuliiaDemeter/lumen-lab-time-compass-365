"""LUMEN LAB · Time Compass 365 — isolated synthetic research demo."""
from pathlib import Path
import streamlit as st

ROOT = Path(__file__).resolve().parent
st.set_page_config(page_title="LUMEN · Time Compass 365", page_icon="☀️", layout="wide")
st.caption("LUMEN LAB · PUBLIC TEST / СИНТЕТИЧНІ ДАНІ")
st.info("Це окремий тестовий інструмент. Не вводьте реальні розклади або приватні нотатки. "
        "Збереження вбудованого календаря залежить від браузера; завжди експортуйте JSON.")
# Only the fixed, repository-owned HTML is rendered, never uploaded HTML.
st.iframe((ROOT / "compass.html").read_text(encoding="utf-8"), height=1400)
left, right = st.columns(2)
with left:
    st.download_button(
        "Завантажити синтетичний JSON",
        (ROOT / "LUMEN_Time_Compass_365_WEB_TEST_backup.json").read_bytes(),
        "LUMEN_Time_Compass_365_WEB_TEST_backup.json",
        "application/json",
    )
with right:
    st.download_button(
        "Завантажити автономний тестовий Компас",
        (ROOT / "compass.html").read_bytes(),
        "LUMEN_Time_Compass_365_WEB_TEST.html",
        "text/html",
    )
st.caption("Робочий календар та попередні моделі LUMEN LAB не підключені. "
           "Для друку або якщо браузер блокує сховище iframe, використайте автономну HTML-копію.")
