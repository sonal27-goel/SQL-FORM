from flask import Flask, render_template, request
import sqlite3
from flask_mail import Mail, Message

app = Flask(__name__)

# -----------------------
# EMAIL CONFIG (GMAIL SMTP)
# -----------------------
app.config['MAIL_SERVER'] = 'smtp.gmail.com'
app.config['MAIL_PORT'] = 587
app.config['MAIL_USE_TLS'] = True
app.config['MAIL_USERNAME'] = 'sonalgoel9413@gmail.com'
app.config['MAIL_PASSWORD'] = 'klwf bvsn bnlv mrsw'

mail = Mail(app)

# -----------------------
# DATABASE SETUP
# -----------------------
def init_db():
    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS contacts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            email TEXT,
            message TEXT
        )
    """)

    conn.commit()
    conn.close()

init_db()

# -----------------------
# HOME PAGE
# -----------------------
@app.route("/")
def home():
    return render_template("index.html")

# -----------------------
# FORM SUBMIT
# -----------------------
@app.route("/submit", methods=["POST"])
def submit():

    name = request.form["name"]
    email = request.form["email"]
    message = request.form["message"]

    # 1. SAVE TO SQLITE
    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO contacts (name, email, message)
        VALUES (?, ?, ?)
    """, (name, email, message))

    conn.commit()
    conn.close()

    # 2. SEND EMAIL TO USER
    msg = Message(
        subject="Thank you for contacting us!",
        sender="yourgmail@gmail.com",
        recipients=[email]
    )

    msg.body = f"""
Hello {name},

We received your message:

"{message}"

We will contact you soon.

Regards,
Team
"""

    mail.send(msg)

    return "Form submitted successfully and email sent!"

# -----------------------
if __name__ == "__main__":
    app.run(debug=True)