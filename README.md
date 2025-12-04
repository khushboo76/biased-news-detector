Biased News Detector
An Explainable NLP system for detecting bias, sentiment, and manipulative language in news. The app highlights stance, sentiment, clickbait language, loaded wording, hyperbole, and readability, and computes a final Biasiness Score (0–100). Built with a modular ML backend and a Streamlit UI for clean deployment.


Overview
Biased News Detector is a modular, open-source NLP solution designed to identify and explain bias signals in news articles. The system combines zero-shot stance classification, sentiment analysis, clickbait detection, and readability metrics to produce a single Biasiness Score, accompanied by an explainable breakdown of contributing factors.

Key strengths:
Explainable NLP breakdown with highlighted biased words
Real-time analysis via a Streamlit UI
Clear separation between data processing, model inference, and UI
Extensible architecture for multilingual and additional bias detectors

Features
Biasiness Score (0–100)
Zero-shot stance classification (neutral, partisan, sensational)
Sentiment analysis (polarity and strength)
Clickbait phrase detection
Loaded/charged language detection
Hyperbole and hedges detection
Readability scoring and penalties
Explainable breakdown with annotated text
Stance confidence and sentiment bars
Sample input toggle in the UI
Dark theme for easier reading

Tech Stack
Frontend: Streamlit
ML/NLP: Hugging Face Transformers, Regex, NLTK
Backend logic: Python modules (src/, utils/)
Model pipelines: BART-MNLI for stance, DistilBERT fine-tuned on SST-2 for sentiment
Highlighting: Regex-based annotation
Architecture: Modular Python package layout

Project Structure
biassed-news-detector/
├── README.md
├── requirements.txt
├── .gitignore
│
├── app/
│ ├── app.py
│ └── init.py
│
├── src/
│ ├── scoring.py
│ ├── pipelines.py
│ ├── patterns.py
│ └── init.py
│
├── utils/
  ├── readability.py
  ├── text_utils.py
  └── init.py

Installation
Clone the repository:

git clone https://github.com/khushboo76/biased-news-detector.git

cd biased-news-detector

Create and activate a Python environment (optional but recommended):

python3 -m venv venv

source venv/bin/activate (Linux/macOS) | venv\Scripts\activate (Windows)

Install dependencies:

pip install -r requirements.txt

Run the Streamlit app:

streamlit run app/app.py

Usage
Open the Streamlit UI to input a news article or snippet.
Review the Biasiness Score and the explainable breakdown.
Inspect highlighted biased words and the annotation panel to understand contributing signals.
Use the sample input toggle to explore built-in examples.

Scoring Mechanism
Biasiness is a weighted composite of multiple signals:
Stance (zero-shot): 50%
Determines neutrality vs. partisan vs. sensational framing.
Sentiment: 15%
Polarized sentiment increases bias.
Clickbait: 15%
Presence of provocative headlines/phrases.

Loaded words: 10%
Use of emotionally charged vocabulary.

Hyperbole + Hedges: 5%
Exaggeration or ambiguity.

Readability: 5%
Higher complexity can indicate manipulation.

All components feed into a final Biasiness Score in the range 0–100, with an explainable breakdown of each component.

Note: Weights can be tuned as the model and data evolve. The architecture is designed to support such changes without breaking the UI.

