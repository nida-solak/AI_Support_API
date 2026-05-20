
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
import joblib
import os

# 1. Genişletilmiş Örnek Veriseti (Dataset)
# Artık her mesajın intent, sentiment ve urgency etiketleri var.
data = {
    "message": [
        "My payment failed and I still got charged.",
        "I was charged twice for my subscription.",
        "How can I reset my password?",
        "My account is locked, I need urgent help!",
        "The app is crashing on my phone whenever I open it.",
        "Where is my refund? It has been a week.",
        "I need a refund for my last order right now.",
        "Thank you so much for the quick response, great service!",
        "Just checking if my order has shipped yet, no rush.",
        "Can I change my delivery address for order #123?"
    ],
    "intent": [
        "billing_problem", "billing_problem", "account_access", 
        "account_access", "technical_issue", "refund_request", 
        "refund_request", "general_inquiry", "order_delay", "general_inquiry"
    ],
    "sentiment": [
        "negative", "negative", "neutral", 
        "negative", "negative", "negative", 
        "negative", "positive", "neutral", "neutral"
    ],
    "urgency": [
        "high", "high", "medium", 
        "high", "medium", "medium", 
        "high", "low", "low", "medium"
    ]
}

df = pd.DataFrame(data)

# 2. Metinleri Vektöre Çevirme (Ortak Çevirmen)
vectorizer = TfidfVectorizer(stop_words="english")
X = vectorizer.fit_transform(df["message"])

# 3. 3 Farklı Yapay Zeka Modelini Eğitme
# Mesajın niyetini anlayan model
intent_model = LogisticRegression(random_state=42)
intent_model.fit(X, df["intent"])

# Mesajın duygusunu anlayan model
sentiment_model = LogisticRegression(random_state=42)
sentiment_model.fit(X, df["sentiment"])

# Mesajın aciliyetini anlayan model
urgency_model = LogisticRegression(random_state=42)
urgency_model.fit(X, df["urgency"])

# 4. Modelleri Kaydetme
os.makedirs("app/ml_models", exist_ok=True)
joblib.dump(vectorizer, "app/ml_models/vectorizer.pkl")
joblib.dump(intent_model, "app/ml_models/intent_model.pkl")
joblib.dump(sentiment_model, "app/ml_models/sentiment_model.pkl")
joblib.dump(urgency_model, "app/ml_models/urgency_model.pkl")

print(" Tüm modeller (Intent, Sentiment, Urgency) başarıyla eğitildi ve kaydedildi!")
