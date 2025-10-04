from confluent_kafka import Consumer, KafkaException
from utils.send_email import sendEmail, createEmail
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
    
