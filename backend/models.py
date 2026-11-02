from sqlalchemy import Column, Integer, String, Text
from backend.database import Base


class Application(Base):
    __tablename__ = "applications"

    id = Column(Integer, primary_key=True, index=True)
    company = Column(String)
    role = Column(String)
    status = Column(String, default="Applied")
    job_description = Column(Text)
    resume_text = Column(Text)
    analysis = Column(Text, nullable=True)
