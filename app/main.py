# from starlette.staticfiles import StaticFiles
from typing import Annotated

from fastapi import Depends, FastAPI, HTTPException, status
from sqlalchemy import or_, select
from sqlalchemy.orm import Session

from app.db import models
from app.db.database import Base, engine, get_db
from app.schemas.notification import NotificationCreate, NotificationResponse
from app.schemas.user import UserCreate, UserLogin, UserResponse

Base.metadata.create_all(bind=engine)

app = FastAPI()

# app.mount("static", StaticFiles(directory="static"), name="static")


@app.get("/")
def health_check():
    return {"status": "ok"}


# aqui pondremos las rutas para el CRUD de usuarios


# Creacion de usuario
@app.post(
    "/api/v1/user", response_model=UserResponse, status_code=status.HTTP_201_CREATED
)
def create_user(user: UserCreate, db: Annotated[Session, Depends(get_db)]):
    existing_user = db.scalar(
        select(models.User).where(
            or_(models.User.email == user.email, models.User.username == user.username)
        )
    )
    if existing_user:
        stringFlag = ""
        if existing_user.username == user.username:
            stringFlag += "Username "
        if existing_user.email == user.email:
            stringFlag += "Email "
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=f"{stringFlag}already exists",
        )
    new_user = models.User(
        username=user.username, email=user.email, hashed_password=user.password
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

# Obtener todas las notificaciones de un usuario
@app.get(
    "/api/v1/user/{user_id}/notifications", response_model=list[NotificationResponse]
)
def get_user_notifications(user_id: int, db: Annotated[Session, Depends(get_db)]):

    notifications = db.scalars(
        select(models.Notification).where(models.Notification.user_id == user_id)
    )
    return notifications

# Login de usuario
@app.post("/api/v1/auth/login")
def login(credentials: UserLogin, db: Annotated[Session, Depends(get_db)]):
    # 1. Buscar al usuario por su email
    user = db.scalar(select(models.User).where(models.User.email == credentials.email))

    # 2. Validar que exista Y que la contraseña coincida
    # TODO(security): Reemplazar `!=` por verify_password(credentials.password, user.hashed_password)
    if not user or user.hashed_password != credentials.password:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password",
        )

    # 3. Respuesta temporal (TODO(security): aquí devolveremos el access_token JWT real)
    return {
        "message": "Login successful",
        "user_id": user.id,
        "email": user.email,
    }


# crud de notificaciones--------------------------------------------------------------------------
# Crear notificacion 
@app.post(
    "/api/v1/notification",
    response_model=NotificationResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_notification(
    notification: NotificationCreate, db: Annotated[Session, Depends(get_db)]
):
    new_notification = models.Notification(
        title=notification.title,
        content=notification.content,
        channel=notification.channel,
        user_id=1,
    )
    db.add(new_notification)
    db.commit()
    db.refresh(new_notification)
    return new_notification


# Obtener notificacion por id - quizas se borre
# @app.get("/api/v1/notification/{notification_id}", response_model=NotificationResponse)
# def get_notification(notification_id: int, db: Annotated[Session, Depends(get_db)]):
#     notification = db.scalar(
#         select(models.Notification).where(models.Notification.id == notification_id)
#     )
#     if not notification:
#         raise HTTPException(
#             status_code=status.HTTP_404_NOT_FOUND,
#             detail="Notification not found",
#         )
#     return notification


# Actualizar notificacion por id
@app.put("/api/v1/notification/{notification_id}", response_model=NotificationResponse)
def update_notification(
    notification_id: int,
    notification: NotificationCreate,
    db: Annotated[Session, Depends(get_db)],
):
    db_notification = db.scalar(
        select(models.Notification).where(models.Notification.id == notification_id)
    )
    if not db_notification:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Notification not found",
        )
    db_notification.title = notification.title
    db_notification.content = notification.content
    db_notification.channel = notification.channel
    db.commit()
    db.refresh(db_notification)
    return db_notification 


# Eliminar notificacion por id
@app.delete(
    "/api/v1/notification/{notification_id}", response_model=NotificationResponse
)
def delete_notification(notification_id: int, db: Annotated[Session, Depends(get_db)]):
    notification = db.scalar(
        select(models.Notification).where(models.Notification.id == notification_id)
    )
    if not notification:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Notification not found",
        )
    db.delete(notification)
    db.commit()
    return notification
