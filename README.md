# PhishGuard — Email Detection Lab

**Live application:** https://phishguard-email-detection.onrender.com

PhishGuard is an educational phishing-email text classification demo built with Python and Flask. It uses CountVectorizer and a Multinomial Naive Bayes model to classify sample email text.

## Try the application

Open the live demo: https://phishguard-email-detection.onrender.com

Paste a fictional or non-sensitive sample email into the analyzer. The application analyzes text only; it does not send emails.

## Technology

- Python
- Flask
- scikit-learn
- CountVectorizer
- Multinomial Naive Bayes
- HTML and CSS

## Important limitations

This is a learning project, not a production security product. Its small synthetic teaching dataset and test-split score do not establish real-world detection performance. False positives and false negatives are possible. Never enter passwords, personal information, confidential messages, or other sensitive data. Do not treat a “Likely legitimate” result as proof that an email is safe; verify unexpected requests through a trusted channel.

## Run locally

1. Clone this repository.
2. Install dependencies:
   `pip install -r requirements.txt`
3. Start the Flask application using the command documented in `app.py`.

## Deployment

The application is deployed on Render from this GitHub repository. The live URL is:

https://phishguard-email-detection.onrender.com
