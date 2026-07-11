# AI Powered Phishing Website Detection System

## Local Run
1. `pip install -r requirements.txt`
2. `python app.py`
3. Open `http://127.0.0.1:5000`

## Deploy Online
See `DEPLOYMENT.md` for step-by-step Render/Railway/PythonAnywhere instructions.

## Files
- `app.py` — Flask web app (main file)
- `feature_extraction.py` — URL feature extraction logic
- `phishing_model_v2.pkl` — Trained Random Forest model
- `tfidf_vectorizer.pkl` — TF-IDF vectorizer for domain text
- `feature_cols.pkl` — Feature column order
- `Procfile`, `runtime.txt` — deployment config (Render/Railway)
- `requirements.txt` — Python dependencies

## Model Info
- Algorithm: Random Forest (structural URL features + character n-gram TF-IDF)
- Test Accuracy: ~84%
- Trained on 6.4 lakh+ URLs

## Limitation
Model is based only on URL text/structure (no live WHOIS/SSL/blacklist checks),
so borderline or brand-new domains may occasionally be misclassified.
