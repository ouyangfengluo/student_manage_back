from fastapi import APIRouter
from pydantic import BaseModel
from models import Course
# 路由对象
router = APIRouter(prefix="/course",tags=["课程管理"])
class CoursePydantic(BaseModel):
    name:str

class Out(BaseModel):
    code:int = 200
    msg:str = "成功！"

# /student/test
@router.get("/test")
async def test():
    return "课程管理"

# post get put delete
# 添加 获取 修改 删除
# post "" 
@router.post("")
async def add(data:CoursePydantic):
    ins = Course(
        **data.dict()
    )
    await ins.save()
    return Out()
@router.put("/{id}")
async def update(id:int,data:CoursePydantic):
    ins = await Course.get_or_none(id=id)
    ins.update_from_dict(
        data.dict()
    )
    await ins.save()
    return Out()
@router.get("")
async def get_all():
    inss = await Course.all()
    return inss
@router.get("/{id}")
async def get_one(id: int):
    ins = await Course.get_or_none(id=id)
    return ins

@router.delete("/{id}")
async def delete(id: int):
    ins = await Course.get_or_none(id=id)
    await ins.delete()
    return Out()

