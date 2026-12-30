#Modelos
from datetime import datetime

from sqlalchemy import DateTime, ForeignKey, Integer, String, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.database import Base


class User(Base):
    __tablename__ = "users"
    id : Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    username : Mapped[str] = mapped_column(String, unique=True, index=True, nullable=False)
    email : Mapped[str] = mapped_column(String, unique=True, index=True, nullable=False)
    hashed_password : Mapped[str] = mapped_column(String, nullable=False)
    created_at : Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), nullable=False)

    #Relacion
    notifications: Mapped[list["Notification"]] = relationship(back_populates="user")

class Notification(Base):
    __tablename__ = "notifications"
    id : Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    title: Mapped[str] = mapped_column(String, nullable=False)
    content: Mapped[str] = mapped_column(String, nullable=False)
    channel: Mapped[str] = mapped_column(String, nullable=False)
    status: Mapped[str] = mapped_column(String(20), default="pending", nullable=False) #pendiente, enviado, fallido
    created_at : Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), nullable=False)

    #Relacion
    user: Mapped["User"] = relationship(back_populates="notifications")

    #Foreign Key
    user_id : Mapped[int] = mapped_column(ForeignKey("users.id"), nullable=False, index=True)