# 学生管理系统后端项目文档

## 项目概述

基于FastAPI框架开发的学生管理系统后端项目，提供了完整的学生、班级、课程、成绩管理功能，以及排名统计和系统管理功能。

## 技术栈

- **后端框架**: FastAPI
- **数据库**: MySQL + Tortoise ORM
- **缓存**: Redis
- **消息队列**: RabbitMQ
- **邮件服务**: SMTP
- **前端**: Vue.js (Vue Router)

## 项目结构

```
back/
├── apis/                    # API接口模块
│   ├── student_api.py      # 学生管理API
│   ├── class_api.py        # 班级管理API
│   ├── course_api.py       # 课程管理API
│   ├── score_api.py        # 成绩管理API
│   ├── ranking_api.py      # 排名统计API
│   └── system_api.py       # 系统管理API
├── models.py               # 数据模型定义
├── server.py               # 主服务器文件
├── server2.py              # 基于消息队列的邮件服务
├── server3.py              # 自动通知任务模块
├── test.py                 # 测试文件
├── package.json            # 前端依赖配置
└── package-lock.json       # 依赖锁定文件
```

## 核心功能模块

### 1. 学生管理模块 (`student_api.py`)

提供学生的增删改查功能：

- **POST** `/student` - 添加学生
- **GET** `/student` - 获取所有学生
- **GET** `/student/{id}` - 获取指定学生
- **PUT** `/student/{id}` - 更新学生信息
- **DELETE** `/student/{id}` - 删除学生

**学生数据结构**:
```python
{
    "name": "学生姓名",
    "gender": "性别",
    "birthday": "生日",
    "address": "地址",
    "email": "邮箱",
    "class__id": "班级ID"
}
```

### 2. 班级管理模块 (`class_api.py`)

提供班级的增删改查功能：

- **POST** `/class` - 添加班级
- **GET** `/class` - 获取所有班级
- **GET** `/class/{id}` - 获取指定班级
- **PUT** `/class/{id}` - 更新班级信息
- **DELETE** `/class/{id}` - 删除班级

**班级数据结构**:
```python
{
    "name": "班级名称"
}
```

### 3. 课程管理模块 (`course_api.py`)

提供课程的增删改查功能：

- **POST** `/course` - 添加课程
- **GET** `/course` - 获取所有课程
- **GET** `/course/{id}` - 获取指定课程
- **PUT** `/course/{id}` - 更新课程信息
- **DELETE** `/course/{id}` - 删除课程

**课程数据结构**:
```python
{
    "name": "课程名称"
}
```

### 4. 成绩管理模块 (`score_api.py`)

提供成绩的增删改查功能，并自动更新Redis排名：

- **POST** `/score` - 添加成绩
- **GET** `/score` - 获取所有成绩
- **GET** `/score/{id}` - 获取指定成绩
- **PUT** `/score/{id}` - 更新成绩
- **DELETE** `/score/{id}` - 删除成绩

**成绩数据结构**:
```python
{
    "score": "分数",
    "student_id": "学生ID",
    "course_id": "课程ID"
}
```

### 5. 排名统计模块 (`ranking_api.py`)

基于Redis ZSet实现的高效排名系统：

- **GET** `/ranking/total_rank` - 获取学生总分排名
- **GET** `/ranking/course_rank/{course_id}` - 获取指定课程排名

### 6. 系统管理模块 (`system_api.py`)

提供系统统计和通知功能：

- **GET** `/system/gender_distribution` - 获取性别分布统计
- **GET** `/system/class_students_num` - 获取班级学生数量统计
- **GET** `/system/age_distribution` - 获取年龄分布统计
- **GET** `/system/info` - 获取系统信息
- **POST** `/system/notice` - 发送邮件通知

## 数据模型

### Student (学生)
```python
class Student(Model):
    id = fields.BigIntField(pk=True, auto_increment=True)
    name = fields.CharField(max_length=20)
    gender = fields.CharField(max_length=1, null=True)
    birthday = fields.DateField(null=True)
    address = fields.CharField(max_length=50, null=True)
    email = fields.CharField(max_length=50, null=True)
    class_ = fields.ForeignKeyField("models.Class", related_name="students")
```

### Class (班级)
```python
class Class(Model):
    id = fields.BigIntField(pk=True, auto_increment=True)
    name = fields.CharField(max_length=20)
```

### Course (课程)
```python
class Course(Model):
    id = fields.BigIntField(pk=True, auto_increment=True)
    name = fields.CharField(max_length=20)
```

### Score (成绩)
```python
class Score(Model):
    id = fields.BigIntField(pk=True, auto_increment=True)
    score = fields.FloatField()
    student = fields.ForeignKeyField("models.Student", related_name="scores")
    course = fields.ForeignKeyField("models.Course", related_name="scores")
```

## 数据库配置

项目使用MySQL数据库，配置信息：
- **数据库URL**: `mysql://root@127.0.0.1:3306/smp`
- **ORM**: Tortoise ORM
- **自动生成表结构**: 启用

## 中间件配置

### CORS配置
```python
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],  # 前端地址
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)
```

### Redis配置
- **主机**: localhost
- **用途**: 缓存、排名统计、访问量统计

### RabbitMQ配置
- **主机**: localhost
- **队列**: emails (持久化队列)
- **用途**: 异步邮件发送

## 特色功能

### 1. 实时排名系统
使用Redis ZSet实现高效的分数排名，支持：
- 单科排名
- 总分排名
- 实时更新

### 2. 统计分析
- 性别分布统计
- 班级人数统计
- 年龄分布统计
- 网站访问量统计

### 3. 异步通知系统
- 邮件队列管理
- 异步邮件发送
- 支持自定义邮件内容

## 部署说明

### 环境要求
- Python 3.7+
- MySQL 5.7+
- Redis 5.0+
- RabbitMQ 3.8+

### 安装依赖
```bash
pip install fastapi uvicorn tortoise-orm redis pika
```

### 启动服务
```bash
python server.py
```

### 访问地址
- **API文档**: http://localhost:8000/docs
- **首页**: http://localhost:8000/

