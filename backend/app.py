from flask import Flask, request, jsonify
from flask_cors import CORS
import re
import math
from collections import Counter

app = Flask(__name__)
CORS(app)

# --- Lightweight ML model (no heavy dependencies) ---
# Uses TF-IDF style scoring + heuristic signals

FAKE_INDICATORS = [
    "shocking", "you won't believe", "mainstream media won't tell you",
    "they don't want you to know", "wake up", "share before deleted",
    "breaking:", "bombshell", "exposed", "secret agenda", "hoax",
    "fake news", "deep state", "crisis actor", "false flag",
    "miracle cure", "doctors hate", "one weird trick", "this will shock you",
    "100%", "guaranteed", "proven", "absolute truth", "undeniable proof",
    "everyone is talking about", "viral", "spread the word", "urgent",
    "the truth about", "what they're hiding", "banned information",
    "censored", "suppressed", "they lied", "government cover",
    "illuminati", "new world order", "chemtrails", "microchip",
    "plandemic", "scamdemic", "bioweapon", "5g causes",
    "all caps", "!!!", "???"
]

CREDIBILITY_INDICATORS = [
    "according to", "researchers found", "study shows", "experts say",
    "data suggests", "evidence indicates", "peer-reviewed", "published in",
    "university", "institute", "department of", "official statement",
    "report released", "statistics show", "survey conducted",
    "analysis of", "based on", "sources confirm", "confirmed by",
    "attributed to", "cited in", "journal", "research paper",
    "clinical trial", "systematic review", "meta-analysis"
]

CLICKBAIT_PATTERNS = [
    r'\b(you won\'t believe|mind.?blowing|jaw.?dropping|epic|insane|unbelievable)\b',
    r'(!!+|\?\?+)',
    r'\b[A-Z]{4,}\b',  # ALL CAPS words
    r'\b(MUST|NEED|HAVE TO|URGENT|BREAKING|ALERT)\b',
    r'(share|forward|repost).{0,20}(before|now|immediately|asap)',
]

def tokenize(text):
    return re.findall(r'\b[a-zA-Z]{3,}\b', text.lower())

def count_caps_ratio(text):
    letters = [c for c in text if c.isalpha()]
    if not letters:
        return 0
    caps = [c for c in letters if c.isupper()]
    return len(caps) / len(letters)

def count_exclamations(text):
    return text.count('!') + text.count('?')

def clickbait_score(text):
    score = 0
    text_lower = text.lower()
    for pattern in CLICKBAIT_PATTERNS:
        matches = re.findall(pattern, text, re.IGNORECASE)
        score += len(matches)
    return score

def analyze_text(text):
    text_lower = text.lower()
    tokens = tokenize(text)
    word_count = len(tokens)

    if word_count == 0:
        return {"error": "Text is too short to analyze."}

    # Count fake/credible indicator matches
    fake_hits = []
    for indicator in FAKE_INDICATORS:
        if indicator in text_lower:
            fake_hits.append(indicator)

    credible_hits = []
    for indicator in CREDIBILITY_INDICATORS:
        if indicator in text_lower:
            credible_hits.append(indicator)

    # Heuristic signals
    caps_ratio = count_caps_ratio(text)
    exclamation_count = count_exclamations(text)
    clickbait = clickbait_score(text)
    sentence_count = max(1, len(re.split(r'[.!?]+', text)))
    avg_sentence_len = word_count / sentence_count

    # Scoring
    fake_score = 0
    credible_score = 0

    # Fake indicators
    fake_score += len(fake_hits) * 8
    fake_score += caps_ratio * 30
    fake_score += min(exclamation_count * 3, 20)
    fake_score += clickbait * 6

    # Short, vague text is suspicious
    if word_count < 20:
        fake_score += 15
    if avg_sentence_len > 40:
        fake_score += 5

    # Credibility indicators
    credible_score += len(credible_hits) * 7

    # Normalize
    raw = fake_score - credible_score
    # Sigmoid-like normalization to 0-100
    fake_probability = 50 + (raw * 1.5)
    fake_probability = max(0, min(100, fake_probability))

    verdict = "LIKELY FAKE" if fake_probability >= 60 else (
        "LIKELY REAL" if fake_probability <= 40 else "UNCERTAIN"
    )

    confidence = abs(fake_probability - 50) * 2  # 0-100

    return {
        "verdict": verdict,
        "fake_probability": round(fake_probability, 1),
        "confidence": round(confidence, 1),
        "signals": {
            "fake_indicators_found": fake_hits[:10],
            "credible_indicators_found": credible_hits[:10],
            "caps_ratio_percent": round(caps_ratio * 100, 1),
            "exclamation_marks": exclamation_count,
            "clickbait_patterns": clickbait,
            "word_count": word_count,
            "avg_sentence_length": round(avg_sentence_len, 1),
        },
        "explanation": build_explanation(verdict, fake_hits, credible_hits, caps_ratio, exclamation_count, clickbait)
    }

def build_explanation(verdict, fake_hits, credible_hits, caps_ratio, exclamations, clickbait):
    parts = []
    if fake_hits:
        parts.append(f"Contains {len(fake_hits)} misleading phrase(s) like '{fake_hits[0]}'")
    if credible_hits:
        parts.append(f"Uses {len(credible_hits)} credible reference(s) like '{credible_hits[0]}'")
    if caps_ratio > 0.2:
        parts.append(f"High use of ALL CAPS ({round(caps_ratio*100)}%)")
    if exclamations > 3:
        parts.append(f"Excessive punctuation ({exclamations} ! or ? marks)")
    if clickbait > 2:
        parts.append(f"Multiple clickbait patterns detected")
    if not parts:
        parts.append("No strong signals detected — context and source verification recommended")
    return ". ".join(parts) + "."


@app.route("/api/analyze", methods=["POST"])
def analyze():
    data = request.get_json()
    if not data or "text" not in data:
        return jsonify({"error": "No text provided"}), 400
    text = data["text"].strip()
    if len(text) < 10:
        return jsonify({"error": "Text too short. Please provide at least a sentence."}), 400
    result = analyze_text(text)
    return jsonify(result)

@app.route("/api/health", methods=["GET"])
def health():
    return jsonify({"status": "ok", "message": "Fake News Detector API running"})

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000, debug=False)
