from tortoise.models import Model
from tortoise import fields
class Student(Model):
    id = fields.BigIntField(pk=True,auto_increment=True)
    name = fields.CharField(max_length=20)
    gender = fields.CharField(max_length = 1,null=True)
    birthday = fields.DateField(null=True)
    address = fields.CharField(max_length=50,null=True)
    email = fields.CharField(max_length=50,null=True)
    class_ = fields.ForeignKeyField("models.Class",related_name="students")
    class Meta:
        table = "student"
        
class Class(Model):
    id = fields.BigIntField(pk=True,auto_increment=True) # 班级ID
    name = fields.CharField(max_length=20) # 班级名称
    class Meta:
        table = "class"
        
        
        
class Course(Model):
    """课程"""
    id = fields.BigIntField(pk=True,auto_increment=True) # 课程ID
    name = fields.CharField(max_length=20) # 课程名称
    
    
    
class Score(Model):
    """成绩"""
    id = fields.BigIntField(pk=True,auto_increment=True) # 成绩ID
    score = fields.FloatField() # 成绩
    # 属于哪个学生
    student = fields.ForeignKeyField("models.Student",related_name="scores")
    # 对应课程
    course = fields.ForeignKeyField("models.Course",related_name="scores")