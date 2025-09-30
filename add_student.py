from database import SessionLocal
from models import Student

db = SessionLocal()
students = [
    Student(id="101", name="Alice", balance=0.0),
    Student(id="102", name="Bob", balance=500.0),
]
db.add_all(students)
db.commit()
db.close()