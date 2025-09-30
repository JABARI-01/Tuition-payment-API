from flask import Flask, send_from_directory, render_template, request, redirect, flash, url_for
import requests, os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
app.secret_key = "q1w2e3r4t5y6u7i8o9p0"

API_URL = os.getenv("API_URL")
API_KEY = os.getenv("API_KEY")
ENDPOINT = os.getenv("API_ENDPOINT")


@app.route("/")
def home():
    return render_template("home.html")

@app.route("/deposit", methods=["GET", "POST"])
def deposit():
    if request.method == "POST":
        student_id = request.form["student_id"]
        amount = request.form["amount"]
        try:
            response = requests.post(
                API_URL,
                headers={"access-token": API_KEY},
                json={"student_id": student_id, "amount": float(amount)},
            )
            if response.status_code == 200:
                tx = response.json()
                flash(f"✅ Deposit of MWK{amount} to student {student_id} successful!", "success")
                if tx.get("id"):
                    receipt_url = f"{ENDPOINT}/download/receipt_{tx['id']}.pdf"
                    flash(f"{receipt_url}","url")
                return redirect(url_for('deposit'))
            else:
                flash(f"❌ Error: {response.json().get('detail')}", "danger")
        except Exception as e:
            flash(f"❌ Request failed: {str(e)}", "danger")

    return render_template("deposit.html")

@app.route('/receipts/<filename>')
def serve_receipt(filename):
    return send_from_directory("../receipts", filename, as_attachment=True)

if __name__ == "__main__":
    app.run(debug=True)