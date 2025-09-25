# app.py
"""
Tao Enlightenment — Streamlit micro-app prototype
Run: pip install streamlit pandas matplotlib tinydb
     streamlit run app.py
"""

import streamlit as st
from tinydb import TinyDB, Query
from datetime import datetime, date
import random
import pandas as pd
import matplotlib.pyplot as plt
import time

DB_PATH = "tao_app_db.json"
db = TinyDB(DB_PATH)
journals_table = db.table("journals")
sessions_table = db.table("sessions")

st.set_page_config(page_title="Tao — Micro Practice", layout="centered")

# --- utility data ---
TAO_QUOTES = [
    "The journey of a thousand miles begins with one step. — Lao Tzu",
    "A good traveler has no fixed plans and is not intent on arriving. — Lao Tzu",
    "Nature does not hurry, yet everything is accomplished. — Lao Tzu",
    "To know yet to think that one does not know is best; Not to know yet to think that one knows will lead to difficulty. — Lao Tzu"
]

def today_key():
    return date.today().isoformat()

def log_session(action, meta=None):
    sessions_table.insert({
        "date": datetime.now().isoformat(),
        "day": today_key(),
        "action": action,
        "meta": meta or {}
    })

# --- UI ---
st.title("☯️ Tao — Micro Practice")
st.write("Short daily practice: quote → breathing → micro-journal")

# Daily quote
st.header("Today's quote")
quote = st.session_state.get("quote") if "quote" in st.session_state else random.choice(TAO_QUOTES)
st.write(f"> {quote}")
if st.button("New quote"):
    quote = random.choice(TAO_QUOTES)
    st.session_state["quote"] = quote
    log_session("new_quote", {"quote": quote})

# Breathing exercise
st.header("Guided Breathing (1 min)")
duration_sec = st.select_slider("Duration", options=[30, 60, 90, 120], value=60)
if st.button("Start breathing"):
    log_session("breathing_start", {"duration": duration_sec})
    st.info("Follow the inhale/exhale prompts below. (You can stop early.)")
    breath = st.empty()
    cycles = duration_sec // 6  # inhale 3s, hold 0s, exhale 3s as simple
    for i in range(cycles):
        breath.markdown("**Inhale...**")
        time.sleep(3)
        breath.markdown("**Exhale...**")
        time.sleep(3)
    breath.markdown("**Done — gentle bow.**")
    log_session("breathing_end", {"duration": duration_sec})

# Micro-journal
st.header("Micro-journal — 2 minutes")
with st.form("journal_form"):
    mood = st.selectbox("Mood tag", ["Calm", "Curious", "Anxious", "Grateful", "Neutral"])
    entry = st.text_area("Write one short reflection
