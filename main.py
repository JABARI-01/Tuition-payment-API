import os
from fastapi import FastAPI, Depends, HTTPException
from fastapi.responses import FileResponse
from sqlalchemy.orm import Session
from database import Base, engine, get_db
from models import Student, Transaction
from schemas import StudentOut, DepositRequest, TransactionOut
from security import verify_api_key
from typing import List

app = FastAPI()
Base.metadata.create_all(bind=engine)

@app.get("/students/{student_id}", response_model=StudentOut)
def get_student(student_id: str, db: Session = Depends(get_db)):
    student = db.query(Student).filter(Student.id == student_id).first()
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
    return student

@app.post("/fees/deposit", response_model=TransactionOut)
def deposit_fee(req: DepositRequest, db: Session = Depends(get_db), _: str = Depends(verify_api_key)):
    student = db.query(Student).filter(Student.id == req.student_id).first()
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")

    student.balance += req.amount
    tx = Transaction(student_id=req.student_id, amount=req.amount)
    db.add(tx)
    db.commit()
    db.refresh(tx)

    from receipt_generator import generate_receipt
    print("Calling generate_receipt()...")  # 👈 for debug
    receipt_path = generate_receipt(
        transaction_id=tx.id,
        student_id=student.id,
        name=student.name,
        amount=req.amount
    )
    print(f"✅ Receipt saved at: {receipt_path}")

    return tx

@app.get("/download/{filename}")
def download_file(filename: str):
    file_path = f"receipts/{filename}"
    if os.path.exists(file_path):
        return FileResponse(path=file_path,filename=filename,media_type="application/octet-stream")
    return {"error": "Internal Server Error"}

@app.get("/admin/transactions", response_model=List[TransactionOut])
def get_transactions(student_id: str = None, db: Session = Depends(get_db), _: str = Depends(verify_api_key)):
    query = db.query(Transaction)
    if student_id:
        query = query.filter(Transaction.student_id == student_id)
    return query.order_by(Transaction.timestamp.desc()).all()

@app.get("/admin/transactions/by-student/{student_id}", response_model=List[TransactionOut])
def get_transactions_by_student(student_id: str, db: Session = Depends(get_db), _: str = Depends(verify_api_key)):
    student = db.query(Student).filter(Student.id == student_id).first()
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
    return student.transactions