from fastapi import FastAPI
from apis.student_api import router as student_router
from apis.class_api import router as class_router
from apis.course_api import router as course_router
from apis.score_api import router as score_router
from apis.system_api import router as system_router
from apis.ranking_api import router as rank_router
from tortoise.contrib.fastapi import register_tortoise
from fastapi.middleware.cors import CORSMiddleware
import uvicorn
import redis
app = FastAPI()
app.include_router(student_router)
app.include_router(class_router)
app.include_router(course_router)
app.include_router(score_router)
app.include_router(system_router)
app.include_router(rank_router)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"], # 把前端地址加入到允许请求后端接口的范围
    allow_credentials=True, # 允许凭证
    allow_methods=["*"],
    allow_headers=["*"]
)
r = redis.Redis(host="localhost",decode_responses=True)
@app.get("/")
async def home():
    # redis 中访问量值+1
    r.hincrby("www_config","fwl",1)
    return "网站首页"

register_tortoise(
    app,
    db_url="mysql://root@127.0.0.1:3306/smp",
    modules={
        "models":["models"]
    },
    generate_schemas=True
)
uvicorn.run(app)