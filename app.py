from flask import Flask, request, jsonify
from flask_cors import CORS
import os
from sendgrid import SendGridAPIClient
from sendgrid.helpers.mail import Mail

app = Flask(__name__)
CORS(app, resources={r"/*": {"origins": "*"}})

TO_EMAIL = os.getenv("TO_EMAIL", "info@ajmerican.com")
FROM_EMAIL = os.getenv("FROM_EMAIL", "no-reply@ajmerican.com")

@app.route("/contact", methods=["POST"])
def contact():
    data = request.form or request.json or {}
    name = data.get("name", "")
    email = data.get("email", "")
    company = data.get("company", "")
    service = data.get("service", "")
    message = data.get("message", "")

    body = f"""New contact request:
Name: {name}
Email: {email}
Company: {company}
Service: {service}

Message:
{message}
"""

    try:
        sg = SendGridAPIClient(os.environ.get("SENDGRID_API_KEY"))
        mail = Mail(from_email=FROM_EMAIL, to_emails=TO_EMAIL, subject=f"[Ajmerican.com] New Contact: {name}", plain_text_content=body)
        sg.send(mail)
        return jsonify({"ok": True}), 200
    except Exception as e:
        return jsonify({"ok": False, "error": str(e)}), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 8000)))
