<p align="center">
  <img src="https://raw.githubusercontent.com/freakintago/PhishGuard-Email-Detection/main/assets/phishguard-banner.svg" alt="Animated PhishGuard — Email Detection Lab banner" width="100%">
</p>

# PhishGuard — Email Detection Lab

<p align="center">
  <strong>Educational phishing-email text classification with Python and machine learning.</strong><br>
  <a href="https://phishguard-email-detection.onrender.com">Launch the live demo</a> ·
  <a href="https://github.com/freakintago/PhishGuard-Email-Detection">View source on GitHub</a>
</p>

<p align="center">
  <img alt="Python" src="https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white">
  <img alt="Flask" src="https://img.shields.io/badge/Flask-Web%20App-000000?logo=flask&logoColor=white">
  <img alt="scikit-learn" src="https://img.shields.io/badge/scikit--learn-ML-F7931E?logo=scikitlearn&logoColor=white">
  <img alt="License" src="https://img.shields.io/badge/Project-Educational-6C63FF">
</p>

---

## ✨ Overview

PhishGuard is a small educational web application that classifies **sample email text** using a machine-learning pipeline built with **CountVectorizer** and **Multinomial Naive Bayes**.

### 🚀 Live application

**[https://phishguard-email-detection.onrender.com](https://phishguard-email-detection.onrender.com)**

The first request may take longer because the free hosting instance can sleep while inactive.

## Features

- Paste sample email text for a model prediction.
- Text-only analysis; the application does not send emails.
- Shows the model prediction and illustrative confidence.
- Displays matched terms when available.
- Responsive interface for desktop and mobile.
- Flask health endpoint at `/healthz`.

## Technology

| Component | Technology |
|---|---|
| Backend | Python, Flask |
| Machine learning | scikit-learn |
| Text features | CountVectorizer |
| Classifier | Multinomial Naive Bayes |
| Frontend | HTML, CSS |
| Hosting | Render |

## Run locally

1. Clone this repository:
   ```bash
   git clone https://github.com/freakintago/PhishGuard-Email-Detection.git
   cd PhishGuard-Email-Detection
   ```
2. Create and activate a virtual environment (recommended).
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Start the app:
   ```bash
   python app.py
   ```
5. Open `http://127.0.0.1:5000` in your browser.

## Project structure

```text
PhishGuard-Email-Detection/
├── app.py
├── model.py
├── requirements.txt
├── render.yaml
├── templates/
│   └── index.html
└── static/
    └── styles.css
```

## ⚠️ Responsible use and limitations

This is a learning demonstration, **not a production anti-phishing service**. It uses a small synthetic teaching dataset; its test-split score does not establish real-world detection performance. False positives and false negatives are possible.

- Use fictional or non-sensitive sample text only.
- Never paste passwords, personal data, confidential messages, or private correspondence.
- A “Likely legitimate” prediction does **not** prove an email is safe.
- Verify unexpected payment, login, or account requests through a trusted channel.

## Deployment

The application is configured for Render using `render.yaml`. Pushes to the connected default branch can trigger automatic deployment according to the Render service settings.

---

<p align="center">
  <strong>Built for learning defensive cybersecurity.</strong><br>
  <sub>PhishGuard · Email Detection Lab</sub>
</p>
