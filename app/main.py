from fastapi import FastAPI, status
from app.schemas.notification import NotificationResponse, NotificationCreate

app = FastAPI()

@app.get("/")
def health_check():
    return {"status": "ok"}

@app.get("/api/v1/notification/{notification_id}", response_model=NotificationResponse)
def get_notification(notification_id: int):
    # aqui devolveremos una notification hardcodeada
    return {
        "id": notification_id,
        "title": "Notification Title",
        "content": "Notification Content",
        "channel": "email",
        "created_at": "Notification Created At",
    }

# @app.post("/api/v1/notification/{notification_id}", response_model=NotificationResponse, status_code=status.HTTP_201_CREATED)
# def create_notification(notification: NotificationCreate):
#         return {
#             "id": 11111,
#             "title": "New title",
#             "content": "New content",
#             "channel": "New channel",
#             "created_at": "New created at",
#         }