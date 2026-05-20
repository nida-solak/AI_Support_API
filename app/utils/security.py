
from fastapi import Security, HTTPException, status
from fastapi.security import APIKeyHeader

# Müşterinin isteği atarken kullanacağı başlığın (Header) adı
API_KEY_NAME = "X-API-Key"
api_key_header = APIKeyHeader(name=API_KEY_NAME, auto_error=False)

# Geçerli API anahtarlarımız (Gerçek projede bu şifreler veritabanında veya .env dosyasında gizlenir)
VALID_API_KEYS = [
    "sk-my-super-secret-upwork-key-2026",
    "sk-client-test-key-123"
]

# Kapıdaki Güvenlik Görevlisi Fonksiyonu
def get_api_key(api_key_header: str = Security(api_key_header)):
    if api_key_header in VALID_API_KEYS:
        return api_key_header
    
    # Eğer anahtar yoksa veya yanlışsa 401 Unauthorized (Yetkisiz) hatası fırlat
    raise HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Geçersiz veya eksik API Anahtarı (API Key)!",
    )
