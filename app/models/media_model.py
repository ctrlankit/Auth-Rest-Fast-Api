from app.core.database import Base
from sqlalchemy import Column, Integer, String,DateTime, func

class Media(Base):
    __tablename__ = "media"
    id = Column(Integer, primary_key=True, index=True)
    model_type = Column(String)
    model_id = Column(Integer)
    type = Column(String)
    name = Column(String)
    role = Column(String)
    path = Column(String)
    file_size = Column(String)
    created_at = Column(
        DateTime(timezone=True), server_default=func.now(), nullable=False
    )
    updated_at = Column(
        DateTime(timezone=True),
        onupdate=func.now(),
        nullable=True,
    )
    deleted_at = Column(DateTime(timezone=True), nullable=True)