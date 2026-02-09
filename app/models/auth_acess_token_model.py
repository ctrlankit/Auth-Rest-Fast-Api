from sqlalchemy import Column, Integer, String, Boolean, DateTime, func
from app.core.database import Base

class AuthAccessToken(Base):
    __tablename__ = "auth_access_token"
    id = Column(Integer, primary_key=True, index=True)
    client_id = Column(Integer)
    access_token = Column(String(191),nullable=True)
    is_revoked = Column(Boolean)
    expires_at = Column(DateTime(timezone=True))
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)