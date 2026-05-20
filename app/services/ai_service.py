
import joblib
import os

# Model dosya yollarını tanımlayalım
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VECTORIZER_PATH = os.path.join(BASE_DIR, "ml_models", "vectorizer.pkl")
INTENT_MODEL_PATH = os.path.join(BASE_DIR, "ml_models", "intent_model.pkl")
SENTIMENT_MODEL_PATH = os.path.join(BASE_DIR, "ml_models", "sentiment_model.pkl")
URGENCY_MODEL_PATH = os.path.join(BASE_DIR, "ml_models", "urgency_model.pkl")

try:
    # Tüm modelleri belleğe yüklüyoruz
    vectorizer = joblib.load(VECTORIZER_PATH)
    intent_model = joblib.load(INTENT_MODEL_PATH)
    sentiment_model = joblib.load(SENTIMENT_MODEL_PATH)
    urgency_model = joblib.load(URGENCY_MODEL_PATH)
except FileNotFoundError:
    raise Exception("Model dosyaları eksik! Lütfen önce train_model.py dosyasını çalıştırın.")

def analyze_ticket_with_custom_ai(message: str) -> dict:
    # 1. Gelen mesajı sayısal vektöre çevir
    X_input = vectorizer.transform([message])
    
    # 2. 3 modelimizi de kullanarak gerçek tahminler yap
    predicted_intent = intent_model.predict(X_input)[0]
    predicted_sentiment = sentiment_model.predict(X_input)[0]
    predicted_urgency = urgency_model.predict(X_input)[0]
    
    # 3. Tahmin edilen niyet tipine göre departman belirle (Kural Tabanlı)
    department_mapping = {
        "billing_problem": "billing_support",
        "refund_request": "billing_support",
        "technical_issue": "technical_support",
        "account_access": "account_security_team",
        "order_delay": "logistics_support",
        "general_inquiry": "customer_service"
    }
    recommended_dept = department_mapping.get(predicted_intent, "customer_service")
    
    return {
        "intent": predicted_intent,
        "sentiment": str(predicted_sentiment),
        "urgency": str(predicted_urgency),
        "department": recommended_dept,
        "summary": f"Analyzed customer message successfully. Route to {recommended_dept}."
    }