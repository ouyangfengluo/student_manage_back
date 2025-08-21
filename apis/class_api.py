from fastapi import APIRouter
from pydantic import BaseModel
from models import Class
# 路由对象
router = APIRouter(prefix="/class",tags=["班级管理"])
class ClassPydantic(BaseModel):
    name:str

class Out(BaseModel):
    code:int = 200
    msg:str = "成功！"

# /student/test
@router.get("/test")
async def test():
    return "班级管理"

# post get put delete
# 添加 获取 修改 删除
# post "" 
@router.post("")
async def add(data:ClassPydantic):
    ins = Class(
        **data.dict()
    )
    await ins.save()
    return Out()
@router.put("/{id}")
async def update(id:int,data:ClassPydantic):
    ins = await Class.get_or_none(id=id)
    ins.update_from_dict(
        data.dict()
    )
    await ins.save()
    return Out()
@router.get("")
async def get_all():
    inss = await Class.all()
    return inss
@router.get("/{id}")
async def get_one(id: int):
    ins = await Class.get_or_none(id=id)
    return ins

@router.delete("/{id}")
async def delete(id: int):
    ins = await Class.get_or_none(id=id)
    await ins.delete()
    return Out()

