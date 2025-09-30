from pydantic import BaseModel
from datetime import datetime

class StudentOut(BaseModel):
    id: str
    name: str
    balance: float
    model_config = {
        "from_attributes": True
    }

class DepositRequest(BaseModel):
    student_id: str
    amount: float

class TransactionOut(BaseModel):
    id: int
    student_id: str
    amount: float
    timestamp: datetime
    model_config = {
        "from_attributes": True
    }