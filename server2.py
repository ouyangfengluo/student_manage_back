# 消费者 发送邮件
import pika
import json
# 建立连接
from email.mime.text import MIMEText
import smtplib
def send_email(receiver = "xxxx@qq.com",text = "请你明天8:30 前往xx 上课"):
    sender = "邮箱"
    password = "密码"
    msg = MIMEText(
        text,
        "plain","utf-8"
    )
    msg["From"] = sender
    msg["To"] = receiver
    msg["Subject"] = "测试邮件"
    smtp = smtplib.SMTP_SSL("smtp.qq.com",465)
    smtp.login(sender,password)
    smtp.sendmail(sender,receiver,msg.as_string())
connection = pika.BlockingConnection(
    pika.ConnectionParameters(
        host="localhost"
    )
)
# 获取通道（魔术棒）
channel = connection.channel()
# 声明待发邮件队列
channel.queue_declare(
    queue="emails",
    durable=True,
)
# 监听待发邮件队列

def callback(ch,method,properties,body):
    info = json.loads(body)
    send_email(info["receiver"],info["text"])
    print(info["receiver"],"发送完毕")
channel.basic_consume(
    queue="emails",
    auto_ack=True,
    on_message_callback=callback,
)
if __name__ == "__main__":
    channel.start_consuming()