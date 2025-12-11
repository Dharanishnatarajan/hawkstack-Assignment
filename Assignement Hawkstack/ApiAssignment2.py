from fastapi import FastAPI, HTTPException

app = FastAPI(title="Course Rating System API")


users = {1: "Alice", 2: "Bob"}

courses = {
    101: "Python Basics",
    102: "Data Structures"
}

enrollments = {(1, 101), (2, 101)}  # example enrolled users

ratings = {}



@app.post("/courses/{courseId}/rating")
def rate_course(courseId: int, body: dict):

    userId = body.get("userId")
    rating = body.get("rating")

    if not (1 <= rating <= 5):
        raise HTTPException(status_code=400, detail="Rating must be between 1 and 5")

    if (userId, courseId) not in enrollments:
        raise HTTPException(status_code=403, detail="User not enrolled in course")

    if (userId, courseId) in ratings:
        raise HTTPException(status_code=409, detail="Rating already submitted")

    ratings[(userId, courseId)] = rating

    return {"message": "Rating submitted successfully"}



@app.get("/courses/{courseId}/rating")
def get_rating(courseId: int):

    course_ratings = [r for (u, c), r in ratings.items() if c == courseId]

    if not course_ratings:
        return {
            "courseId": courseId,
            "averageRating": 0,
            "totalRatings": 0
        }

    avg = sum(course_ratings) / len(course_ratings)

    return {
        "courseId": courseId,
        "averageRating": avg,
        "totalRatings": len(course_ratings)
    }
