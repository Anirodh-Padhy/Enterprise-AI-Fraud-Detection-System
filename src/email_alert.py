import smtplib

from email.mime.text import MIMEText

# ---------------------------------------------------
# SEND EMAIL ALERT
# ---------------------------------------------------

def send_email_alert(probability):

    sender_email = "YOUR_EMAIL@gmail.com"

    sender_password = "YOUR_APP_PASSWORD"

    receiver_email = "RECEIVER_EMAIL@gmail.com"

    subject = "🚨 Fraud Alert Detected"

    body = f"""

    High Risk Fraud Transaction Detected.

    Fraud Probability: {probability:.2%}

    """

    msg = MIMEText(body)

    msg["Subject"] = subject

    msg["From"] = sender_email

    msg["To"] = receiver_email

    try:

        server = smtplib.SMTP(
            "smtp.gmail.com",
            587
        )

        server.starttls()

        server.login(
            sender_email,
            sender_password
        )

        server.sendmail(
            sender_email,
            receiver_email,
            msg.as_string()
        )

        server.quit()

        return True

    except Exception as e:

        print(e)

        return False