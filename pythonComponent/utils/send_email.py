import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart


def createEmail(receiver_email:str,sender_email:str, blog_name:str):
    # Create the email
    msg = MIMEMultipart()
    msg["From"] = sender_email
    msg["To"] = receiver_email
    msg["Subject"] = f"You got a new follower"
    body = f"Hello,\n\nCongratulations, you got a new follower from your blog:-> {blog_name}!\n\nRegards,\nYour Script"
    msg.attach(MIMEText(body, "plain"))
    return msg


def sendEmail(receiver_email:str,sender_email:str,app_password:str,msg:MIMEMultipart):
    try:
        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()  # Secure connection
        server.login(sender_email, app_password)
        server.sendmail(sender_email, receiver_email, msg.as_string())
        print("✅ Email sent successfully!")
    except Exception as e:
        print("❌ Error:", e)
    finally: 
        server.quit()