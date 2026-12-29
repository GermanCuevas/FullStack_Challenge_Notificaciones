from enum import Enum
from pydantic import BaseModel, ConfigDict, Field
from datetime import datetime

class ChannelEnum(str, Enum):
    EMAIL = "email"
    PUSH = "push"
    SMS = "sms"

class NotificationBase(BaseModel):
    title: str = Field(min_length=1,max_length=50)
    content: str = Field(min_length=1)
    channel: ChannelEnum

class NotificationCreate(NotificationBase):
    pass

class NotificationResponse(NotificationBase):
    model_config = ConfigDict(from_attributes=True)
    id: int
    status: str
    created_at: datetime


