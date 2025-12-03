from transformers import pipeline
import streamlit as st

@st.cache_resource(show_spinner=False)
def load_pipelines():
    zshot = pipeline("zero-shot-classification",
                     model="facebook/bart-large-mnli")
    sent = pipeline("sentiment-analysis",
                    model="distilbert-base-uncased-finetuned-sst-2-english")
    return zshot, sent
