
from fastapi import FastAPI
from app.routes.api import router
from app.database import engine, Base
import app.models.db_models # Tabloların okunabilmesi için şart

# Uygulama başlarken veritabanı dosyasını ve tablolarını otomatik oluştur
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Custom AI Customer Support API",
    description="A local ML-based API that analyzes customer messages.",
    version="1.0.0"
)

app.include_router(router)

@app.get("/")
def read_root():
    return {"message": "Custom AI Support API is running. Go to /docs to test it."}
