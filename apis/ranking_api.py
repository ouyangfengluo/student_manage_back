from fastapi import APIRouter
from pydantic import BaseModel
from models import Score,Student,Course
import redis
r = redis.Redis(host="localhost",decode_responses=True)
# 路由对象
router = APIRouter(prefix="/ranking",tags=["排名"])

@router.get("/total_rank")
async def get_total_score_ranking():
    """获取每个学生的排名信息"""
    courses = await Course.all()
    student_score = {}
    for course in courses:
        
        rankings = r.zrevrange(f"score_rank:{course.id}",0,-1,withscores=True)
        for student_id,score in rankings:
            if student_id in student_score:
                student_score[student_id] += score
            else:
                student_score[student_id] = score
    all_rankings = []
    for student_id in student_score:
        student = await Student.get(id=int(student_id))
        all_rankings.append(
            {
                "student_id":student_id,
                "student_name":student.name,
                "score":student_score[student_id],
                
            }
        )
    all_rankings.sort(key=lambda x:x["score"] ,reverse=True)
    return all_rankings

@router.get("/course_rank/{course_id}")
async def get_course_score_ranking(course_id:int):
    """获取某科排名信息"""
    rankings = r.zrevrange(f"score_rank:{course_id}",0,-1,withscores=True)
    result_rankings = []
    for  student_id,score in rankings:
        student = await Student.get(id=int(student_id))
        result_rankings.append(
            {
                "student_id":student_id,
                "student_name":student.name,
                "score":score,
                
            }
        )
        
    return result_rankings
