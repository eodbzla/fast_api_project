from fastapi import FastAPI
from course import course_router
import uvicorn

app = FastAPI()

@app.get("/")
async def root():
    return {
        "msg" : "course api server"
    }

app.include_router(course_router)

if __name__ == '__main__':
    uvicorn.run("main:app", host = "0.0.0.0", port = 8000, reload = True)