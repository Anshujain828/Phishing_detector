"""
AI Powered Phishing Website Detection System — Web App
Run with:  python app.py
Then open: http://127.0.0.1:5000
"""

from flask import Flask, render_template, request, jsonify
import joblib
import pandas as pd
from scipy.sparse import hstack, csr_matrix
from feature_extraction import extract_features, normalize_url

app = Flask(__name__)

# ---------- Load trained model artifacts ----------
model = joblib.load('phishing_model_v2.pkl')
tfidf = joblib.load('tfidf_vectorizer.pkl')
feature_cols = joblib.load('feature_cols.pkl')


def predict_url(url):
    struct_feats = extract_features(url)
    struct_df = pd.DataFrame([struct_feats])[feature_cols]
    domain = normalize_url(url).split('/')[0]
    tfidf_vec = tfidf.transform([domain])
    combined = hstack([csr_matrix(struct_df.values), tfidf_vec]).tocsr()
    pred = model.predict(combined)[0]
    prob = model.predict_proba(combined)[0]
    label = "Malicious" if pred == 1 else "Safe"
    confidence = round(prob[pred] * 100, 2)
    return label, confidence


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/predict', methods=['POST'])
def predict():
    data = request.get_json(silent=True) or {}
    url = (data.get('url') or '').strip()

    if not url:
        return jsonify({'error': 'URL is required'}), 400

    label, confidence = predict_url(url)
    return jsonify({'url': url, 'label': label, 'confidence': confidence})


if __name__ == '__main__':
    import os
    import socket

    def find_free_port(preferred_ports):
        for p in preferred_ports:
            try:
                with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
                    s.bind(('127.0.0.1', p))
                    return p
            except OSError:
                continue
        # Fall back: let the OS pick any free port
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.bind(('127.0.0.1', 0))
            return s.getsockname()[1]

    port = int(os.environ.get('PORT', 0)) or find_free_port([5050, 8000, 8080, 8888, 3000, 4000])

    print("\n" + "=" * 50)
    print(f"  Open this in your browser:  http://127.0.0.1:{port}")
    print("=" * 50 + "\n")

    app.run(host='0.0.0.0', port=port, debug=False)
