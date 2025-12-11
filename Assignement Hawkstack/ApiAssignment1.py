from fastapi import FastAPI, HTTPException

app = FastAPI(title="Course Enrollment & Progress API")


users = {1: "Alice", 2: "Bob"}

courses = {
    101: "Python Basics",
    102: "Data Structures"
}

lessons = {
    101: [1, 2, 3, 4],
    102: [1, 2]
}

enrollments = set()

completed_lessons = set()


@app.post("/courses/{courseId}/enroll")
def enroll(courseId: int, body: dict):

    userId = body.get("userId")

    if userId not in users:
        raise HTTPException(status_code=404, detail="User not found")

    if courseId not in courses:
        raise HTTPException(status_code=404, detail="Course not found")

    if (userId, courseId) in enrollments:
        return {"message": "User already enrolled"}   # idempotent

    enrollments.add((userId, courseId))
    return {"message": "User enrolled successfully"}



@app.post("/courses/{courseId}/lessons/{lessonId}/complete")
def complete_lesson(courseId: int, lessonId: int, body: dict):

    userId = body.get("userId")

    if (userId, courseId) not in enrollments:
        raise HTTPException(status_code=403, detail="User not enrolled in this course")

    if lessonId not in lessons.get(courseId, []):
        raise HTTPException(status_code=404, detail="Lesson not found")

    key = (userId, courseId, lessonId)

    if key in completed_lessons:
        return {"message": "Lesson was already completed"}  # idempotent

    completed_lessons.add(key)
    return {"message": "Lesson marked as completed"}



@app.get("/users/{userId}/courses/{courseId}/progress")
def get_progress(userId: int, courseId: int):

    if (userId, courseId) not in enrollments:
        raise HTTPException(status_code=403, detail="User not enrolled in this course")

    total = len(lessons.get(courseId, []))
    completed = sum(
        1 for l in lessons.get(courseId, [])
        if (userId, courseId, l) in completed_lessons
    )

    percentage = (completed / total * 100) if total > 0 else 0

    return {
        "userId": userId,
        "courseId": courseId,
        "completedLessons": completed,
        "totalLessons": total,
        "progressPercentage": percentage
    }
