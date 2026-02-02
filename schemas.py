from pydantic import BaseModel, EmailStr, validator
from typing import Optional, List, Dict, Any, Union
from datetime import datetime
from enum import Enum


# Auth schemas
class UserCreate(BaseModel):
    email: EmailStr
    password: str


class UserLogin(BaseModel):
    email: EmailStr
    password: str


class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"


class UserOut(BaseModel):
    id: int
    email: str
    role: str
    rating: int
    created_at: datetime

    class Config:
        from_attributes = True


# Task schemas
class TaskCreate(BaseModel):
    subject: str
    topic: str
    difficulty: int
    statement: str
    answer_type: str
    correct_answer: Dict[str, Any]
    checker_type: str
    checker_config: Optional[Dict[str, Any]] = {}


class TaskOut(BaseModel):
    id: int
    subject: str
    topic: str
    difficulty: int
    statement: str
    answer_type: str

    class Config:
        from_attributes = True


class TaskWithAnswer(TaskOut):
    correct_answer: Dict[str, Any]
    checker_type: str
    checker_config: Dict[str, Any]


class SubmissionCreate(BaseModel):
    answer: Dict[str, Any]
    time_ms: Optional[int] = None


class SubmissionOut(BaseModel):
    id: int
    task_id: int
    answer: Dict[str, Any]
    is_correct: bool
    time_ms: Optional[int]
    created_at: datetime

    class Config:
        from_attributes = True


class MatchOut(BaseModel):
    id: int
    status: str
    task: TaskOut
    started_at: Optional[datetime]
    ended_at: Optional[datetime]
    players: List[Dict[str, Any]]

    class Config:
        from_attributes = True


class UserStats(BaseModel):
    total_submissions: int
    correct_submissions: int
    accuracy: float
    average_time_ms: Optional[float]
    by_subject: Dict[str, Dict[str, Any]]
    by_topic: Dict[str, Dict[str, Any]]


class WSMessage(BaseModel):
    type: str
    data: Optional[Dict[str, Any]] = None


class UserUpdateAdmin(BaseModel):
    role: Optional[str] = None
    rating: Optional[int] = None