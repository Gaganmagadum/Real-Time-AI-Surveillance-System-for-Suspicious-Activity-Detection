import smtplib
from email.message import EmailMessage

SENDER_EMAIL = "your_email@gmail.com"
APP_PASSWORD = "your_app_password"

msg = EmailMessage()
msg['Subject'] = "Alert"
msg['From'] = SENDER_EMAIL
msg['To'] = "receiver@gmail.com"
msg.set_content("Suspicious Activity Detected")

with smtplib.SMTP_SSL('smtp.gmail.com',465) as smtp:
    smtp.login(SENDER_EMAIL,APP_PASSWORD)
    smtp.send_message(msg)