from fastapi import APIRouter
from pydantic import BaseModel
from models import Score
import redis
r = redis.Redis(host="localhost",decode_responses=True)
# 路由对象
router = APIRouter(prefix="/score",tags=["分数管理"])
class ScorePydantic(BaseModel):
    score:float
    student_id:int
    course_id:int

class Out(BaseModel):
    code:int = 200
    msg:str = "成功！"

# /score/test
@router.get("/test")
async def test():
    return "分数管理"

# post get put delete
# 添加 获取 修改 删除

# 提交 分数信息 
# post "" 
def update_ranking(course_id,student_id,score):
    r.zadd(f"score_rank:{course_id}",{
        student_id:
        score
    })
@router.post("")
async def add(data:ScorePydantic):
    ins = Score(
        **data.dict()
    )
    await ins.save()
    update_ranking(ins.course_id,ins.student_id,ins.score)
    return Out()
@router.put("/{id}")
async def update(id:int,data:ScorePydantic):
    ins = await Score.get_or_none(id=id)
    ins.update_from_dict(
        data.dict()
    )
    await ins.save()
    update_ranking(ins.course_id,ins.student_id,ins.score)
    return Out()
@router.get("")
async def get_all():
    inss = await Score.all()
    return inss
@router.get("/{id}")
async def get_one(id: int):
    ins = await Score.get_or_none(id=id)
    return ins

@router.delete("/{id}")
async def delete(id: int):
    ins = await Score.get_or_none(id=id)
    await ins.delete()
    # 当前分数 -> 0
    update_ranking(ins.course_id,ins.student_id,0)
    return Out()

