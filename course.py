from fastapi import APIRouter
from model import Course
import json

course_router = APIRouter()

@course_router.get("/courses")
async def get_courses():

    with open("courses.json", "r", encoding = "utf-8") as f:
        data = json.load(f)

    return {
        "courses" : data
    }

@course_router.post("/courses")
async def add_course(course: Course):
    with open("courses.json", "r", encoding ="utf-8") as f:
        data = json.load(f)

    data.append({
        "course_name": course.course_name,
	    "year": course.year,
	    "semester": course.semester,
	    "grade":  course.grade
    })

    with open("courses.json", "w", encoding = "utf-8") as f:
        json.dump(data, f, ensure_ascii = False, indent = 2)

    return{
        "msg" : "course added successfully" 
    }