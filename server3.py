# 定时通知
# 消费者 发送邮件
import schedule
import pika
import json
import time
# 建立连接
from email.mime.text import MIMEText
import smtplib
from models import Student
import asyncio
from tortoise import Tortoise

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
async def init_db():
    await Tortoise.init(
        db_url="mysql://root@127.0.0.1:3306/smp",
        modules={
        "models":["models"]
    },
    )
async def notice():
    print("开始执行")
    await init_db()
    students = await Student.all()
    
    for student in students:
        data = {
            "receiver":student.email,
            "text":f"{student.name} 你好！ 请记得去上课！",
            
        }
        channel.basic_publish(
        exchange='',routing_key="emails",
        body=json.dumps(data)
        )
def run_notice_task():
    asyncio.run(notice())
def main():
    schedule.every().day.at("09:00").do(run_notice_task)
    print("开始执行定时任务")   
    while True:
        schedule.run_pending()
        time.sleep(60)


if __name__ == "__main__":
    main()