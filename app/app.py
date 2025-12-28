import sys, os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import streamlit as st
import nltk
import regex
import re

from src.pipelines import load_pipelines
from src.scoring import compute_bias
from src.patterns import CLICKBAIT_PATTERNS


# NLTK downloads
for pkg in ["punkt", "wordnet"]:
    try:
        nltk.data.find(f"tokenizers/{pkg}" if pkg=="punkt" else f"corpora/{pkg}")
    except LookupError:
        nltk.download(pkg)


# Page config and dark theme
st.set_page_config(page_title="Biased News Detector",
                   page_icon="📰", layout="wide")

st.markdown("""
<style>
body, .css-1d391kg {background-color: #121212; color: #e0e0e0;}
[data-testid="stSidebar"] {background-color: #1e1e1e; color: #e0e0e0;}
textarea, .stTextArea>div>div>textarea {background-color: #222222; color: #e0e0e0;}
hr {border-color: #444444;}
h3 {color:#f39c12;}
</style>
""", unsafe_allow_html=True)

st.title("📰 Biased News Detector")
st.caption("Explainable bias signals: stance, sentiment, clickbait & readability.")


# Loading ML pipelines
zshot, sent = load_pipelines()


# Sidebar
with st.sidebar:
    st.header("📌 Options")
    st.markdown("""
**Biasiness (0–100)** combines multiple signals:
- Zero-shot stance (50%)
- Sentiment intensity (15%)
- Clickbait cues (15%)
- Loaded/charged wording (10%)
- Hedges & hyperbole (5%)
- Readability penalty (5%)
""")
    st.markdown("---")
    sample = st.checkbox("Use sample news")

# Sample input
default_text = """The ruling party's recent policy move has sparked outrage across the country, 
with critics calling it a disaster for democratic institutions. Allegedly, sources say the 
decision undermines minority rights and consolidates power unduly. Analysts term it a radical 
shift, and opposition leaders warn of a sham procedure that could destabilize governance.""" \
    if sample else ""

text = st.text_area("Paste news text:", value=default_text, height=260)



# UI — Analysis Section
if st.button("Analyze") and text.strip():
    results = compute_bias(text, zshot, sent)

    sentiment_label = results["sentiment"]
    bias_val = results["score"]

    col1, col2 = st.columns([1, 2], gap="medium")

    #LEFT COLUMN
    with col1:

        # Bias Score Bar
        st.subheader("Biasiness Score")

        if bias_val < 40:
            color = "#2ecc71"
        elif bias_val < 70:
            color = "#f1c40f"
        else:
            color = "#e74c3c"

        st.markdown(
            f"<div style='background-color:#333;padding:5px;border-radius:5px;'>"
            f"<div style='width:{bias_val}%;background-color:{color};padding:5px 0;"
            f"border-radius:5px;text-align:center;color:#000;font-weight:bold'>"
            f"{bias_val}/100</div></div>",
            unsafe_allow_html=True
        )

        # Sentiment Bar (Negative / Neutral / Positive)
        st.subheader("Sentiment")
        segments = {
            "Negative": "#c0392b",
            "Neutral": "#f39c12",
            "Positive": "#27ae60"
        }

        html_segments = ""
        for seg_label, seg_color in segments.items():
            active = "font-weight:bold;border:2px solid #fff;" if seg_label == sentiment_label else ""
            html_segments += (
                f"<div style='width:33.33%;display:inline-block;background-color:{seg_color};"
                f"padding:5px 2px;text-align:center;color:#000;{active}'>{seg_label}</div>"
            )

        st.markdown(
            f"<div style='background-color:#333;border-radius:5px;overflow:hidden;'>{html_segments}</div>",
            unsafe_allow_html=True
        )

        # Sentiment % Bar
        st.subheader("Sentiment Analysis (Negative vs Positive)")
        neg_percent = 100 if sentiment_label == "Negative" else 0
        pos_percent = 100 if sentiment_label == "Positive" else 0

        st.markdown(
            f"""
            <div style='background-color:#333;border-radius:5px;overflow:hidden;height:15px;display:flex;'>
                <div style='width:{neg_percent}%;background-color:#c0392b;'></div>
                <div style='width:{pos_percent}%;background-color:#27ae60;'></div>
            </div>
            <div style='display:flex;justify-content:space-between;color:#e0e0e0;font-size:12px;'>
                <span>Negative {neg_percent}%</span>
                <span>Positive {pos_percent}%</span>
            </div>
            """,
            unsafe_allow_html=True
        )


    #RIGHT COLUMN
    with col2:
        st.subheader("Signals & Highlights")
        st.markdown(f"- **Stance:** {results['stance']} (Conf: {results['stance_conf']})")
        st.markdown(f"- **Clickbait patterns:** {results['clickbait_count']}")
        st.markdown(f"- **Loaded words:** {', '.join(set(results['loaded_words']))}")
        st.markdown(f"- **Hedges & Hyperbole:** {', '.join(set(results['hedge_hyperbole']))}")
        st.markdown(f"- **Readability (Flesch):** {results['readability']}")

        # Text highlighting
        highlighted = text

        # Highlight loaded + hedges
        for w in results['loaded_words'] + results['hedge_hyperbole']:
            highlighted = regex.sub(
                rf"(?i)\b{regex.escape(w)}\b",
                f"<span style='background-color:#e67e22;color:#000;font-weight:bold'>{w}</span>",
                highlighted
            )

        # Highlight clickbait
        for p in CLICKBAIT_PATTERNS:
            highlighted = regex.sub(
                p,
                lambda m: f"<span style='background-color:#c0392b;color:#fff;font-weight:bold'>{m.group(0)}</span>",
                highlighted,
                flags=regex.I
            )

        st.markdown("#### Annotated Text")
        st.markdown(highlighted, unsafe_allow_html=True)


# Footer
st.markdown("---")
st.caption("Note: Heuristic demo. Bias is context-dependent. Use alongside source credibility checks.")
