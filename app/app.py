"""
app.py
======
OpenBété — Interactive Corpus Explorer (Streamlit Web App)

Run:
    cd app && streamlit run app.py

Features:
    - Browse and search the Bété–French corpus
    - Filter by category, difficulty, intent
    - View corpus statistics and charts
    - Lightweight rule-based translation lookup
"""

import streamlit as st
import json
import pandas as pd
from pathlib import Path
from collections import Counter
import sys

# Allow imports from project scripts
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

from load_corpus import load_corpus, get_entries
from search import (
    filter_by_category, filter_by_difficulty,
    filter_by_intent, advanced_filter,
    search_french, search_bete, list_categories
)

# ---------------------------------------------------------------------------
# Page config
# ---------------------------------------------------------------------------

st.set_page_config(
    page_title="OpenBété — Corpus Explorer",
    page_icon="🌍",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------------------------------------------------------------------
# Load data (cached)
# ---------------------------------------------------------------------------

@st.cache_data
def load_data():
    corpus_path = ROOT / "data" / "processed" / "corpus.json"
    corpus = load_corpus(corpus_path)
    entries = get_entries(corpus)
    meta = corpus["metadata"]
    df = pd.DataFrame(entries)
    return entries, df, meta

entries, df, meta = load_data()

# ---------------------------------------------------------------------------
# Sidebar
# ---------------------------------------------------------------------------

with st.sidebar:
    st.image("https://img.shields.io/badge/OpenBété-v1.0.0-orange", width=160)
    st.title("🌍 OpenBété")
    st.caption("Bété–French Parallel Corpus")
    st.markdown("---")

    st.subheader("🔍 Filters")
    categories = ["(all)"] + sorted(df["category"].unique())
    sel_cat = st.selectbox("Semantic Category", categories)

    difficulties = ["(all)", "A1", "A2", "B1", "B2"]
    sel_diff = st.selectbox("Difficulty (CEFR)", difficulties)

    intents = ["(all)"] + sorted(df["intent"].unique())
    sel_intent = st.selectbox("Intent", intents)

    st.markdown("---")
    search_query = st.text_input("🔎 Search French sentences", placeholder="e.g. mange, dort...")
    search_bete_query = st.text_input("🔎 Search Bété text", placeholder="e.g. ɲú, lí...")

    st.markdown("---")
    st.markdown("**Dataset**")
    st.metric("Total entries", meta["total_entries"])
    st.metric("Language pair", meta["language_pair"].upper())
    st.caption(f"Dialect: {meta['dialect']}")

# ---------------------------------------------------------------------------
# Apply filters
# ---------------------------------------------------------------------------

filtered = entries

if sel_cat != "(all)":
    filtered = filter_by_category(filtered, sel_cat)
if sel_diff != "(all)":
    filtered = filter_by_difficulty(filtered, sel_diff)
if sel_intent != "(all)":
    filtered = filter_by_intent(filtered, sel_intent)
if search_query:
    filtered = search_french(filtered, search_query)
if search_bete_query:
    filtered = search_bete(filtered, search_bete_query)

# ---------------------------------------------------------------------------
# Main content
# ---------------------------------------------------------------------------

tab1, tab2, tab3 = st.tabs(["📖 Browse Corpus", "📊 Statistics", "ℹ️ About"])

# --- Tab 1: Browse ---
with tab1:
    st.subheader(f"Sentence Pairs  ({len(filtered)} results)")

    if not filtered:
        st.info("No entries match the current filters.")
    else:
        # Table view
        display_df = pd.DataFrame(filtered)[
            ["id", "french", "bete_zedigbo", "category", "difficulty", "intent", "tense"]
        ].rename(columns={
            "bete_zedigbo": "bété (Zédígbo)",
            "difficulty": "level"
        })
        st.dataframe(
            display_df,
            use_container_width=True,
            hide_index=True,
            height=400
        )

        # Expandable detailed view
        with st.expander("📋 Detailed entry view (first 10 results)"):
            for e in filtered[:10]:
                col1, col2 = st.columns(2)
                with col1:
                    st.markdown(f"**`{e['id']}`** · {e['category']} · {e['difficulty']}")
                    st.markdown(f"🇫🇷 **{e['french']}**")
                with col2:
                    st.markdown(f"&nbsp;")
                    st.markdown(f"🟠 **{e['bete_zedigbo']}**")
                if e.get("notes"):
                    st.caption(f"📌 {e['notes']}")
                st.divider()

# --- Tab 2: Statistics ---
with tab2:
    st.subheader("Corpus Statistics")

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Total Pairs", len(entries))
    col2.metric("Categories", df["category"].nunique())
    col3.metric("Unique French tokens", df["french"].str.split().explode().nunique())
    col4.metric("Unique Bété tokens", df["bete_zedigbo"].str.split().explode().nunique())

    st.markdown("---")
    col_a, col_b = st.columns(2)

    with col_a:
        st.markdown("**Category Distribution**")
        cat_counts = df["category"].value_counts().reset_index()
        cat_counts.columns = ["category", "count"]
        st.bar_chart(cat_counts.set_index("category"))

    with col_b:
        st.markdown("**Difficulty Distribution**")
        diff_counts = df["difficulty"].value_counts().reset_index()
        diff_counts.columns = ["level", "count"]
        st.bar_chart(diff_counts.set_index("level"))

    st.markdown("---")
    col_c, col_d = st.columns(2)

    with col_c:
        st.markdown("**Intent Distribution**")
        intent_counts = df["intent"].value_counts().reset_index()
        intent_counts.columns = ["intent", "count"]
        st.bar_chart(intent_counts.set_index("intent"))

    with col_d:
        st.markdown("**Tense Distribution**")
        tense_counts = df["tense"].value_counts().reset_index()
        tense_counts.columns = ["tense", "count"]
        st.bar_chart(tense_counts.set_index("tense"))

    st.markdown("---")
    st.markdown("**Top 20 French Word Frequencies**")
    import re as _re
    all_tokens = df["french"].str.lower().str.replace(r"[?!.,;:]", "", regex=True).str.split().explode()
    freq = all_tokens.value_counts().head(20).reset_index()
    freq.columns = ["token", "count"]
    st.bar_chart(freq.set_index("token"))

# --- Tab 3: About ---
with tab3:
    st.subheader("About OpenBété")
    st.markdown(f"""
**OpenBété** is an open-source Bété–French parallel corpus for NLP research and digital language preservation.

| Property | Value |
|---|---|
| Language | Bété (Zédígbo dialect) |
| ISO 639-3 | `bev` |
| Region | Gagnoa, Côte d'Ivoire |
| Language family | Niger-Congo › Kru › Bété |
| Total entries | {meta['total_entries']} |
| Version | {meta['version']} |
| License | CC BY 4.0 |

### Citation
```bibtex
@misc{{openbete2025,
  title     = {{OpenBété: A Low-Resource Bété–French Parallel Corpus}},
  year      = {{2025}},
  url       = {{https://github.com/YOUR_USERNAME/OpenBete}}
}}
```

### Links
- [GitHub Repository](https://github.com/YOUR_USERNAME/OpenBete)
- [Masakhane — African NLP Community](https://www.masakhane.io)
- [Glottolog: bete1252](https://glottolog.org/resource/languoid/id/bete1252)
    """)
