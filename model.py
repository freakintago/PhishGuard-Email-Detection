import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score, classification_report

# Synthetic teaching examples only; not a real-world benchmark.
TRAINING_DATA = [
("Congratulations, you won a prize. Claim it now using this link.",1),
("Urgent: verify your account immediately to avoid suspension.",1),
("Your bank account is locked. Confirm your password now.",1),
("You have won a lottery. Send your details to receive the money.",1),
("Action required: update your payment information today.",1),
("Your mailbox will be disabled. Sign in to restore access.",1),
("Unusual activity detected. Verify your identity through this link.",1),
("You are selected for a cash reward. Claim your gift now.",1),
("Invoice overdue. Open the attachment and pay immediately.",1),
("Your package is on hold. Pay a small fee to release delivery.",1),
("Confirm your account details to prevent permanent closure.",1),
("Your subscription has expired. Enter card details to renew.",1),
("Security alert: your password expires today. Login now.",1),
("You have an unpaid tax refund waiting. Submit bank information.",1),
("Click here to receive your exclusive reward before it expires.",1),
("We noticed a problem with your account. Verify your credentials.",1),
("Your payment failed. Update billing details using this link.",1),
("Final warning: immediate action is required to unlock your account.",1),
("Claim your free voucher by entering your personal information.",1),
("Your account will be closed unless you confirm your details.",1),
("Please review the attached document before our meeting tomorrow.",0),
("Hi, are we still meeting for lunch at noon?",0),
("The project report is ready. I have attached the latest version.",0),
("Thank you for your help with the presentation yesterday.",0),
("The team meeting has moved to Thursday at 10 AM.",0),
("Can you send me the notes from today's lecture?",0),
("Your appointment is confirmed for Monday at 3 PM.",0),
("Here is the agenda for our weekly department meeting.",0),
("I will be out of the office next Friday. Please contact Maya.",0),
("The invoice for your recent purchase is attached for your records.",0),
("Please find the class timetable attached to this email.",0),
("Thanks for registering. We look forward to seeing you at the event.",0),
("The requested document has been uploaded to the shared folder.",0),
("Could you review the draft and share your feedback?",0),
("Your order has shipped. The tracking number is in your account.",0),
("Reminder: the workshop begins tomorrow at 9 AM.",0),
("I have received your message and will reply this afternoon.",0),
("The maintenance window is scheduled for Saturday evening.",0),
("Please find the meeting minutes attached.",0),
("Your library book is due next week. You can renew it online.",0),
]

def train_model():
    frame = pd.DataFrame(TRAINING_DATA, columns=["email", "label"])
    x_train, x_test, y_train, y_test = train_test_split(
        frame["email"], frame["label"], test_size=0.25,
        random_state=42, stratify=frame["label"]
    )
    vectorizer = CountVectorizer(lowercase=True, stop_words="english")
    x_train_vec = vectorizer.fit_transform(x_train)
    x_test_vec = vectorizer.transform(x_test)
    model = MultinomialNB()
    model.fit(x_train_vec, y_train)
    predictions = model.predict(x_test_vec)
    metrics = {
        "accuracy": round(float(accuracy_score(y_test, predictions))*100, 1),
        "report": classification_report(y_test, predictions,
            target_names=["Legitimate", "Phishing"], output_dict=True, zero_division=0),
        "sample_count": len(frame),
    }
    return model, vectorizer, metrics

def predict_email(text, model, vectorizer):
    probabilities = model.predict_proba(vectorizer.transform([text]))[0]
    prediction = int(model.predict(vectorizer.transform([text]))[0])
    indicators = ["urgent","verify","password","account","suspended","locked",
                  "claim","winner","prize","payment","click","bank","credential",
                  "immediately","reward","refund"]
    found = [term for term in indicators if term in text.lower()]
    return {
        "label": "Phishing-like" if prediction else "Likely legitimate",
        "class_name": "danger" if prediction else "safe",
        "confidence": round(float(max(probabilities))*100, 1),
        "indicators": found,
        "message": ("The model found language patterns commonly associated with phishing."
                    if prediction else
                    "The model did not find strong phishing-like patterns in this sample."),
    }
