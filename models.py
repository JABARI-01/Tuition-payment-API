from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from database import Base

class Student(Base):
    __tablename__ = "students"
    id = Column(String, primary_key=True, index=True)
    name = Column(String)
    balance = Column(Float, default=0.0)

    transactions = relationship("Transaction", back_populates="student")

class Transaction(Base):
    __tablename__ = "transactions"
    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(String, ForeignKey("students.id"))
    amount = Column(Float)
    timestamp = Column(DateTime, default=datetime.utcnow)

    student = relationship("Student", back_populates="transactions")