# 🔍 FakeScope — Fake News Detector

A full-stack fake news detection app built with **Python (Flask)** backend and a **pure HTML/JS** frontend. Deployable on Netlify in minutes.

---

## 📁 Project Structure

```
fake-news-detector/
├── backend/
│   ├── app.py              ← Flask API (Python)
│   └── requirements.txt    ← Python dependencies
└── frontend/
    ├── index.html          ← Full UI (deploy to Netlify)
    └── netlify.toml        ← Netlify config
```

---

## 🖥️ Run Locally in VS Code

### Prerequisites
- Python 3.8+ installed
- VS Code installed
- A modern browser

---

### Step 1 — Open the project in VS Code

Open the `fake-news-detector` folder in VS Code:
```
File → Open Folder → select fake-news-detector/
```

---

### Step 2 — Set up the Python backend

Open a **VS Code terminal** (`Ctrl + `` ` ```) and run:

```bash
cd backend
pip install -r requirements.txt
python app.py
```

You should see:
```
 * Running on http://127.0.0.1:5000
```

✅ The API is now live at `http://localhost:5000`

---

### Step 3 — Open the frontend

Simply open `frontend/index.html` in your browser.  
**Easiest way:** Right-click `index.html` in VS Code → **Open with Live Server** (install the Live Server extension if needed).

Or just double-click `frontend/index.html` to open it directly.

---

### Step 4 — Use the app

- Paste any news text or headline into the textarea
- Click **Analyze Now**
- See the verdict, fake probability gauge, and signal breakdown!

---

## 🌐 Deploy Frontend to Netlify (Free)

> The frontend is a static HTML file — deploy in 2 minutes!

### Option A: Drag & Drop (Easiest)

1. Go to **https://netlify.com** and sign in (free account)
2. Go to **Sites** → click **"Add new site"** → **"Deploy manually"**
3. Drag and drop the entire **`frontend/`** folder onto the Netlify page
4. Your site is live instantly! You'll get a URL like `https://fakescope-xxx.netlify.app`

### Option B: Git Deploy

1. Push this project to GitHub
2. In Netlify → **Add new site** → **Import from Git**
3. Set **Base directory** to `frontend`
4. Set **Publish directory** to `frontend`
5. Click **Deploy**

---

## ☁️ Deploy Backend (for Production)

For a fully hosted app, deploy the Flask backend to one of these free tiers:

| Platform | Steps |
|----------|-------|
| **Render** | Connect GitHub repo, set root to `backend/`, start command: `python app.py` |
| **Railway** | Connect GitHub, set `backend/` as root, auto-detects Flask |
| **PythonAnywhere** | Upload `app.py`, install deps, set WSGI to your app |

After deploying the backend, update `index.html` line:
```js
const BACKEND_URL = "http://localhost:5000"; // ← replace with your hosted URL
```
Change to:
```js
const BACKEND_URL = "https://your-backend.onrender.com";
```

---

## 🔬 How It Works

The detection engine uses:

| Signal | Description |
|--------|-------------|
| **Fake Indicator Dictionary** | 30+ phrases like "you won't believe", "they don't want you to know" |
| **Credibility Indicators** | 20+ phrases like "peer-reviewed", "according to researchers" |
| **Caps Ratio** | High uppercase usage is a common fake news marker |
| **Clickbait Patterns** | Regex detection of sensationalist patterns |
| **Punctuation Abuse** | Excessive `!!!` and `???` count |
| **Text Length** | Very short vague text scores higher suspicion |

All signals are combined into a **0–100 fake probability score**.

---

## 🛠️ Tech Stack

- **Backend**: Python 3, Flask, Flask-CORS
- **Frontend**: Vanilla HTML, CSS, JavaScript (no frameworks needed)
- **Hosting**: Netlify (frontend) + Render/Railway (backend)
- **ML**: Heuristic NLP — no heavy ML libraries required!

---

## 📝 License

MIT License — free to use and modify.
