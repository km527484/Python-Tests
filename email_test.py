import smtplib
from email.message import EmailMessage


def send_email():
    # Hard-coded email settings
    smtp_server = "smtp.gmail.com"
    smtp_port = 587

    sender_email = "example@gmail.com"
    sender_password = "password"   # App password
    recipient_email = "example@gmail.com"

    subject = "Test Email from Python"
    body = "Hello! This email was sent using a Python function. Ur a baburdoodle."

    # Create the email
    msg = EmailMessage()
    msg["From"] = sender_email
    msg["To"] = recipient_email
    msg["Subject"] = subject
    msg.set_content(body)

    # Send the email
    with smtplib.SMTP(smtp_server, smtp_port) as server:
        server.starttls()
        server.login(sender_email, sender_password)
        server.send_message(msg)

    print("Email sent successfully!")


# Call the function
send_email()
