from confluent_kafka import Consumer, KafkaException
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import json


sender_email = "brofactory2020@gmail.com"
app_password = "qzfq nlqt aogk gqed"   # generated from Google App Passwords

conf = {
    'bootstrap.servers': 'localhost:9092',
    'group.id': 'python-blog-consumer',
    'auto.offset.reset': 'earliest'
}

consumer = Consumer(conf)
consumer.subscribe(['feed-topic'])

def createEmail(receiver_email:str, blog_name:str):
    # Create the email
    msg = MIMEMultipart()
    msg["From"] = sender_email
    msg["To"] = receiver_email
    msg["Subject"] = f"You got a new follower"
    body = f"Hello,\n\nCongratulations, you got a new follower from your blog:-> {blog_name}!\n\nRegards,\nYour Script"
    msg.attach(MIMEText(body, "plain"))
    return msg

def sendEmail(receiver_email:str,msg:MIMEMultipart):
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

print("📡 Listening for blog messages...")

try:
    while True:
        msg = consumer.poll(10.0)  # waits 1s
        if msg is None:
            continue
        if msg.error():
            raise KafkaException(msg.error())
        else:
            value = msg.value().decode('utf-8')
            try:
                blog = json.loads(value)
                print("📩 New Blog Received:", blog)
                msg = createEmail(blog['Email'],blog['Title'])
                sendEmail(blog['Email'],msg)
            except json.JSONDecodeError:
                print("⚠️ Non-JSON message:", value)

except KeyboardInterrupt:
    print("👋 Stopping consumer...")
finally:
    consumer.close()
    
