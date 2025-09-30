from reportlab.pdfgen import canvas
import os
from datetime import datetime

def generate_receipt(transaction_id, student_id, name, amount):
    # Ensure receipts folder exists
    receipts_dir = os.path.join(os.getcwd(), "receipts")
    os.makedirs(receipts_dir, exist_ok=True)

    file_path = f"receipts/receipt_{transaction_id}.pdf"

    c = canvas.Canvas(file_path)
    c.setFont("Helvetica", 12)

    c.drawString(100, 750, "📄 School Fee Receipt")
    c.drawString(100, 720, f"Transaction ID: {transaction_id}")
    c.drawString(100, 700, f"Student ID: {student_id}")
    c.drawString(100, 680, f"Name: {name}")
    c.drawString(100, 660, f"Amount Paid: MWK{amount:.2f}")
    c.drawString(100, 640, f"Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

    c.save()
    return file_path
