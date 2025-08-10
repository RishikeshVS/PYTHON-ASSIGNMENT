from sqlalchemy import Column, String, Text, DateTime, Boolean, Integer, ARRAY
from config.database import Base
from datetime import datetime

class Article(Base):
    __tablename__ = "articles"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    body = Column(Text, nullable=False)
    author = Column(String)
    source = Column(String)
    tags = Column(ARRAY(String))
    timestamp = Column(DateTime, default=datetime.utcnow)
    read_status = Column(Boolean, default=False)
