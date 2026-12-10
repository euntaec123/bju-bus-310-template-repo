"""Serve the self-contained BUS 310 board through Streamlit."""
from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components


st.set_page_config(page_title="Houston leads rideshare collections", layout="wide")
dashboard = Path(__file__).resolve().parent / "data" / "dashboard.html"
components.html(dashboard.read_text(encoding="utf-8"), height=1100, scrolling=True)
