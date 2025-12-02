import re
import regex
import streamlit as st
from transformers import pipeline
import nltk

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


# Loading models

@st.cache_resource(show_spinner=False)
def load_models():
    zshot = pipeline("zero-shot-classification",
                     model="facebook/bart-large-mnli")
    sent = pipeline("sentiment-analysis",
                    model="distilbert-base-uncased-finetuned-sst-2-english")
    return zshot, sent

zshot, sent = load_models()

# Lexicons / patterns

CLICKBAIT_PATTERNS = [
    r"\b(?:you won't believe|shocking|mind[- ]?blowing|jaw[- ]?dropping|top \d+|what happens next|secrets? (?:revealed|exposed)|unbelievable|insane|ultimate guide|everything you need to know|this will change your life|literally|incredible|amazing|crazy|must see|epic|game[- ]?changer|exclusive reveal)\b"
]

LOADED_LANGUAGE = [
    "outrage", "disaster", "corrupt", "traitor", "evil", "fake", "propaganda",
    "incompetent", "sham", "radical", "extremist", "toxic", "woke", "anti-national",
    "scandal", "illegitimate", "heroic", "glorious", "crisis", "unethical", "manipulative",
    "oppressive", "tyranny", "unlawful", "catastrophe", "threat", "outrageous", "betrayal",
    "controversial", "destructive", "fraud", "conspiracy", "exploit", "unprecedented"
]


HEDGE_WORDS = [
    "allegedly", "reportedly", "claims", "could", "might", "unconfirmed", "sources say",
    "possibly", "appears to", "seems", "tends to", "arguably", "potentially", "likely", "suggests"
]

HYPERBOLE = [
    "always", "never", "everyone", "no one", "all", "none", "every", "nobody",
    "everything", "unprecedented", "once-in-a-lifetime", "revolutionary", "massive",
    "dramatic", "extreme", "radical", "game[- ]?changer", "mind[- ]?blowing", "insane",
    "life[- ]?changing", "staggering", "catastrophic", "legendary", "ultimate"
]

BIAS_LABELS = ["neutral/objective", "opinionated", "sensational", "partisan-left", "partisan-right"]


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
    controversial_toggle = st.checkbox("Use sample")

# Text input
default_text = """The ruling party's recent policy move has sparked outrage across the country, with critics calling it a disaster for democratic institutions. Allegedly, sources say the decision undermines minority rights and consolidates power unduly. Analysts term it a radical shift, and opposition leaders warn of a sham procedure that could destabilize governance.""" \
    if controversial_toggle else ""

text = st.text_area("Paste news text:", value=default_text, height=260)


# Helper functions

def count_matches(patterns, text):
    total, spans = 0, []
    for p in patterns:
        for m in regex.finditer(p, text, flags=regex.I):
            total += 1
            spans.append((m.start(), m.end()))
    return total, spans

def count_keywords(keywords, text):
    tokens = regex.findall(r"\p{L}+", text.lower())
    hits = []
    s = set([k.lower() for k in keywords])
    for tok in tokens:
        if tok in s:
            hits.append(tok)
    return len(hits), hits

def readability_flesch(text):
    sentences = max(1, len(re.split(r"[.!?]+", text)))
    words = regex.findall(r"\p{L}+", text)
    syllables = sum(len(re.findall(r"[aeiouy]+", w.lower())) for w in words)
    W = max(1, len(words))
    S = sentences
    score = 206.835 - 1.015 * (W / S) - 84.6 * (syllables / W)
    return max(-50, min(120, score))

# Placeholder heuristic for bias scoring 
def bias_score_0_100(text):

    # Zero-shot stance
    z_res = zshot(text[:512], BIAS_LABELS, multi_label=False)
    label = z_res["labels"][0]
    conf = z_res["scores"][0]

   
    # Sentiment
    sent_res = sent(text[:512])[0]
    sentiment_label = sent_res["label"]  # POSITIVE / NEGATIVE
    sentiment_strength = sent_res["score"]

   
    # Clickbait / loaded / hedge
    cb_count, _ = count_matches(CLICKBAIT_PATTERNS, text)
    ll_count, ll_hits = count_keywords(LOADED_LANGUAGE, text)
    hh_count, hh_hits = count_keywords(HEDGE_WORDS + HYPERBOLE, text)


    # Readability
    readability = readability_flesch(text)


    # Bias score calculation
    label_weight = {
        "neutral/objective": 10,
        "opinionated": 65,
        "sensational": 80,
        "partisan-left": 75,
        "partisan-right": 75,
    }
    z = label_weight.get(label, 60) * (0.5 + 0.5*conf) * 0.5
    s = (sentiment_strength*100) * 0.15
    cb = min(100, cb_count*40) * 0.15
    ll = min(100, ll_count*10) * 0.10
    hh = min(100, hh_count*8) * 0.05
    r = max(0, 60 - readability) * 0.05

    total_score = min(100.0, round(z+s+cb+ll+hh+r,1))

    return {
        "score": total_score,
        "stance": label,
        "stance_conf": round(conf,3),
        "sentiment": sentiment_label.capitalize(),
        "sentiment_strength": round(sentiment_strength,3),
        "clickbait_count": cb_count,
        "loaded_words": ll_hits,
        "hedge_hyperbole": hh_hits,
        "readability": round(readability,1)
    }



# Analysis
if st.button("Analyze") and text.strip():
    results = bias_score_0_100(text)
    sentiment_label = results["sentiment"]

    # Columns layout
    col1, col2 = st.columns([1, 2], gap="medium")

    # Column 1: Biasiness & Sentiment bars

    with col1:
        # Biasiness bar
        st.subheader("Biasiness Score")
        bias_val = results["score"]
        if bias_val < 40:
            color = "#2ecc71"
        elif bias_val < 70:
            color = "#f1c40f"
        else:
            color = "#e74c3c"
        st.markdown(f"<div style='background-color:#333;padding:5px;border-radius:5px;'>"
                    f"<div style='width:{bias_val}%;background-color:{color};padding:5px 0;border-radius:5px;text-align:center;color:#000;font-weight:bold'>{bias_val}/100</div></div>", unsafe_allow_html=True)

        # Three-part sentiment category bar
        st.subheader("Sentiment")
        segments = {
            "Negative": "#c0392b",
            "Neutral": "#f39c12",
            "Positive": "#27ae60"
        }
        html_segments = ""
        for seg_label, seg_color in segments.items():
            active_style = "font-weight:bold;border:2px solid #fff;" if seg_label == sentiment_label else ""
            html_segments += (
                f"<div style='width:33.33%;display:inline-block;background-color:{seg_color};"
                f"padding:5px 2px;text-align:center;color:#000;{active_style}'>{seg_label}</div>"
            )
        st.markdown(f"<div style='background-color:#333;border-radius:5px;overflow:hidden;'>{html_segments}</div>", unsafe_allow_html=True)

        # Third bar: Sentiment % Negative vs Positive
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


    # Column 2: Signals & Highlights
    with col2:
        st.subheader("Signals & Highlights")
        st.markdown(f"- **Stance:** {results['stance']} (Conf: {results['stance_conf']})")
        st.markdown(f"- **Clickbait patterns:** {results['clickbait_count']}")
        st.markdown(f"- **Loaded/charged words:** {', '.join(set(results['loaded_words']))}")
        st.markdown(f"- **Hedges & Hyperbole:** {', '.join(set(results['hedge_hyperbole']))}")
        st.markdown(f"- **Readability (Flesch):** {round(results['readability'],1)}")

        # Annotated text
        highlighted = text
        for w in results['loaded_words'] + results['hedge_hyperbole']:
            highlighted = regex.sub(rf"(?i)\b{regex.escape(w)}\b", f"<span style='background-color:#e67e22;color:#000;font-weight:bold'>{w}</span>", highlighted)
        for p in CLICKBAIT_PATTERNS:
            highlighted = regex.sub(p, lambda m: f"<span style='background-color:#c0392b;color:#fff;font-weight:bold'>{m.group(0)}</span>", highlighted, flags=regex.I)
        st.markdown("#### Annotated Text")
        st.markdown(highlighted, unsafe_allow_html=True)

st.markdown("---")
st.caption("Note: Heuristic demo. Bias is context-dependent. Use alongside source credibility checks.")
