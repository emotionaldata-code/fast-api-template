from sqlalchemy import Column, Integer, String
from app.config.database import Base


class TableTest(Base):
    __tablename__ = "table_test"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), unique=True, index=True)
