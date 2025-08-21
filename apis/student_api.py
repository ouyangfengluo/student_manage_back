from fastapi import APIRouter
from pydantic import BaseModel
from models import Student
# 路由对象
router = APIRouter(prefix="/student",tags=["学生管理"])
class StudentPydantic(BaseModel):
    name:str
    gender:str = None
    birthday:str = None
    address:str = None
    email:str = None
    class__id:int = None

class Out(BaseModel):
    code:int = 200
    msg:str = "成功！"

# /student/test
@router.get("/test")
async def test():
    return "学生管理"

# post get put delete
# 添加 获取 修改 删除

# 提交 学生信息 
# post "" 
@router.post("")
async def add(data:StudentPydantic):
    ins = Student(
        **data.dict()
    )
    await ins.save()
    return Out()
@router.put("/{id}")
async def update(id:int,data:StudentPydantic):
    ins = await Student.get_or_none(id=id)
    ins.update_from_dict(
        data.dict()
    )
    await ins.save()
    return Out()
@router.get("")
async def get_all():
    inss = await Student.all()
    return inss
@router.get("/{id}")
async def get_one(id: int):
    ins = await Student.get_or_none(id=id)
    return ins

@router.delete("/{id}")
async def delete(id: int):
    ins = await Student.get_or_none(id=id)
    await ins.delete()
    return Out()

