from fastapi import FastAPI, HTTPException

app = FastAPI(title="Course Access Control API")


users = {1: "Alice", 2: "Bob"}

courses = {
    101: "Python Basics",
    102: "Data Structures"
}

lessons = {
    101: [1, 2, 3, 4],
    102: [1, 2]
}

enrollments = {(1, 101), (2, 102)}   # Example enrolled users



@app.get("/courses/{courseId}/lessons")
def get_lessons(courseId: int, userId: int):
    """
    Only enrolled users can access lessons.
    Others should receive 403 Forbidden.
    """

    if courseId not in courses:
        raise HTTPException(status_code=404, detail="Course not found")

    if (userId, courseId) not in enrollments:
        raise HTTPException(status_code=403, detail="User not enrolled in this course")

    return {
        "courseId": courseId,
        "lessons": lessons.get(courseId, [])
    }
