# AI Phishing URL Detector — Deployment Guide

## Option 1: Render.com (Recommended — Free, Easy)

1. **GitHub pe code upload karein:**
   - Ek naya GitHub repository banayein
   - Is folder ki saari files usme upload karein (`app.py`, `feature_extraction.py`, `*.pkl`, `requirements.txt`, `Procfile`, `runtime.txt`)

2. **Render pe account banayein:** https://render.com (GitHub se free signup)

3. **New Web Service banayein:**
   - Dashboard → "New +" → "Web Service"
   - Apna GitHub repo connect karein
   - Settings:
     - **Build Command:** `pip install -r requirements.txt`
     - **Start Command:** `gunicorn app:app`
     - **Instance Type:** Free
   - "Create Web Service" click karein

4. 2-3 minute me deploy ho jayega, aapko ek public URL milega jaise:
   `https://your-app-name.onrender.com`

---

## Option 2: Railway.app (Free tier)

1. https://railway.app pe GitHub se signup karein
2. "New Project" → "Deploy from GitHub repo" → apna repo select karein
3. Railway apne aap `Procfile` detect kar lega aur deploy kar dega
4. "Settings" → "Generate Domain" se public URL milega

---

## Option 3: PythonAnywhere (Free, beginner-friendly)

1. https://www.pythonanywhere.com pe free account banayein
2. "Files" tab se saari files upload karein
3. "Web" tab → "Add a new web app" → Flask select karein
4. WSGI config file me `app.py` ka path point karein
5. Reload karein — URL milega: `yourusername.pythonanywhere.com`

---

## Important Notes

- **Model file size:** `phishing_model_v2.pkl` ~34 MB ka hai. Free tier platforms (Render/Railway) isse aasani se handle kar lete hain, lekin agar limit cross ho to `n_estimators` kam karke model retrain kiya ja sakta hai.
- **GitHub file size limit:** GitHub par single file 100MB tak allowed hai, isliye ye .pkl files directly upload ho jayengi.
- **Environment:** Sab files (`app.py`, `feature_extraction.py`, `.pkl` files) **same folder** me hone chahiye jab deploy karein.
- Local testing ke liye: `python app.py` → `http://127.0.0.1:5000`
- Production/deployment ke liye `gunicorn app:app` use hota hai (already `Procfile` me set hai)
