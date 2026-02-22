import json
import os
import smtplib
from datetime import datetime
from email.mime.text import MIMEText
from dotenv import load_dotenv

load_dotenv()

ALERT_FILE = "alerts.json"

SENDER_EMAIL = os.getenv("SENDER_EMAIL")
APP_PASSWORD = os.getenv("APP_PASSWORD")
RECEIVER_EMAIL = os.getenv("RECEIVER_EMAIL")


def send_email_notification(risk, location, confidence):
    subject = "🔥 Forest Fire Alert Detected!"

    body = f"""
    🚨 FOREST FIRE ALERT 🚨

    Risk Level: {risk}
    Location: {location}
    Confidence: {confidence:.2f}%

    Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

    Immediate action required.
    """

    msg = MIMEText(body)
    msg["Subject"] = subject
    msg["From"] = SENDER_EMAIL
    msg["To"] = RECEIVER_EMAIL

    try:
        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
        server.login(SENDER_EMAIL, APP_PASSWORD)
        server.send_message(msg)
        server.quit()
        print("Email Sent Successfully ✅")
    except Exception as e:
        print("Email Error:", e)


def save_alert(risk, location, image_name):
    alert_data = {
        "risk": risk,
        "location": location,
        "image": image_name,
        "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "status": "Email Sent to Forest Office"
    }

    if os.path.exists(ALERT_FILE):
        with open(ALERT_FILE, "r") as f:
            alerts = json.load(f)
    else:
        alerts = []

    alerts.append(alert_data)

    with open(ALERT_FILE, "w") as f:
        json.dump(alerts, f, indent=4)