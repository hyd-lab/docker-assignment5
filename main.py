from fastapi import FastAPI
from pydantic import BaseModel
import json
import os

app = FastAPI()
FILE_NAME = "courses.json"

class Course(BaseModel):
    course_name: str
    year: str
    semester: str
    grade: str

@app.get("/courses")
async def get_courses() -> list:
    if not os.path.exists(FILE_NAME):
        return []
        
    with open(FILE_NAME, "r", encoding="utf-8") as f:
        data = json.load(f)
    return data

@app.post("/courses")
async def add_course(course: Course) -> dict:
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r", encoding="utf-8") as f:
            data = json.load(f)
    else:
        data = []

    data.append(course.model_dump())

    with open(FILE_NAME, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

    return {"msg": "새로운 수강기록이 추가되었습니다.", "data": course}