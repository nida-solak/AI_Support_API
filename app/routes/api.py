
from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from app.models.schemas import TicketRequest, TicketResponse
from app.services.ai_service import analyze_ticket_with_custom_ai
from app.database import get_db
from app.models.db_models import TicketRecord

# Güvenlik fonksiyonumuzu içeri aktarıyoruz
from app.utils.security import get_api_key

router = APIRouter()

# Rotaya api_key bağımlılığını (Depends) ekledik
@router.post("/analyze-ticket", response_model=TicketResponse)
async def analyze_ticket(
    request: TicketRequest, 
    db: Session = Depends(get_db),
    api_key: str = Depends(get_api_key)  # <-- Yeni güvenlik kalkanımız
):
    try:
        # 1. Yapay zeka ile analizi yap
        analysis_result = analyze_ticket_with_custom_ai(request.message)
        
        # 2. Veritabanına kaydedilecek bilet objesini oluştur
        new_ticket = TicketRecord(
            message=request.message,
            intent=analysis_result["intent"],
            sentiment=analysis_result["sentiment"],
            urgency=analysis_result["urgency"],
            department=analysis_result["department"]
        )
        
        # 3. Veriyi tabloya ekle ve kaydet
        db.add(new_ticket)
        db.commit()
        db.refresh(new_ticket)
        
        # 4. Sonucu dön
        return analysis_result
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    