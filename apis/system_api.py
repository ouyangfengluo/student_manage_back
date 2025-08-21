from fastapi import APIRouter
from models import Student,Class
from pydantic import BaseModel
import datetime
from email.mime.text import MIMEText
import smtplib
import pika
import redis
r = redis.Redis(host="localhost",decode_responses=True)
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
class OutGender(BaseModel):
    male_count:int = None
    female_count:int = None
class NoticeInfo(BaseModel):
    receiver:str
    text:str
class Out(BaseModel):
    code:int = 200
    msg:str = "success"
# 路由对象
router = APIRouter(prefix="/system",tags=["系统管理"])
@router.get("/gender_distribution")
async def gender_distribution():
    """获取性别的分布"""
    male_count = await Student.filter(gender="男").count()
    female_count = await Student.filter(gender="女").count()
    return OutGender(male_count=male_count,female_count=female_count)



@router.get("/class_students_num")
async def class_students_num():
    """获取班级学生数量"""
    # [
    #     {
    #         "class_name":"",
    #         "student_num":0
    #     },
    #     {
    #         "class_name":"",
    #         "student_num":0
    #     },
    # ]
    class_infos = []
    clsses = await Class.all()
    for class_ in clsses:
        students_num = await class_.students.all().count()
        class_infos.append(
            {
                "class_name":class_.name,
                "student_num":students_num,
            }
        )
    return class_infos


@router.get("/age_distribution")
async def age_distribution():
    """获取年龄分布"""
    students = await Student.all()
    # {
    #    20:3,
    #    19:4, 
    #    22:5
    # }
    age_distribution_dict = {
        # 20:0
    }
    for student in students:
        today = datetime.date.today() # 获取当前的日期
        age = today.year -  student.birthday.year
        if age in age_distribution_dict:
            age_distribution_dict[age]  += 1
        else:
            age_distribution_dict[age] = 1
    return age_distribution_dict
@router.get("/info")
async def info():
    www_config = r.hgetall("www_config")
    return www_config


def send_email(receiver = "1459673171@qq.com",text = "请你明天8:30 前往xx 上课"):
    sender = "1459673171@qq.com"
    password = "lnbppkbbbtbbggah"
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
@router.post("/notice")
async def send_email_server(data:NoticeInfo):
    # send_email(data.receiver,data.text)
    channel.basic_publish(
        exchange='',routing_key="emails",
        body=data.json()
    )
    return Out()
    