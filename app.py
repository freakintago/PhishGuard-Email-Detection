from flask import Flask, render_template, request
from model import train_model, predict_email

app = Flask(__name__)
model, vectorizer, metrics = train_model()

@app.get("/")
def home():
    return render_template("index.html", result=None, metrics=metrics)

@app.post("/analyze")
def analyze():
    email_text = request.form.get("email_text", "").strip()
    if not email_text:
        result = {"error": "Paste some email text before analyzing."}
    elif len(email_text) > 12000:
        result = {"error": "Please keep the sample under 12,000 characters."}
    else:
        result = predict_email(email_text, model, vectorizer)
    return render_template("index.html", result=result, metrics=metrics)

@app.get("/healthz")
def health():
    return {"status": "ok", "service": "PhishGuard"}

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
