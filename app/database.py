
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# Veritabanı dosyamızın adı (Projenin ana dizininde tickets.db diye bir dosya oluşacak)
SQLALCHEMY_DATABASE_URL = "sqlite:///./tickets.db"

# Veritabanı motorunu çalıştırıyoruz (SQLite'a özel ayarla)
engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)

# Veritabanı oturumu (Session)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Tablo modellerimizi türeteceğimiz ana sınıf
Base = declarative_base()

# API'nin veritabanına bağlanıp işlem bittikten sonra bağlantıyı kapatmasını sağlayan fonksiyon
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
        