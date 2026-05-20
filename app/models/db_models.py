
from sqlalchemy import Column, Integer, String, DateTime
from datetime import datetime
from app.database import Base

class TicketRecord(Base):
    __tablename__ = "tickets"

    id = Column(Integer, primary_key=True, index=True)
    message = Column(String)
    intent = Column(String)
    sentiment = Column(String)
    urgency = Column(String)
    department = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)
    