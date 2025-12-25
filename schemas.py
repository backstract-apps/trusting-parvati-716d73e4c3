from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    username: Optional[str]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    username: Optional[str]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Projects(BaseModel):
    created_by_id: Optional[int]=None
    name: Optional[str]=None
    status: Optional[str]=None
    due_date_dt: Optional[datetime.date]=None
    created_at_dt: Optional[Any]=None


class ReadProjects(BaseModel):
    created_by_id: Optional[int]=None
    name: Optional[str]=None
    status: Optional[str]=None
    due_date_dt: Optional[datetime.date]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Tasks(BaseModel):
    project_id: Optional[int]=None
    assigned_to_id: Optional[int]=None
    title: Optional[str]=None
    status: Optional[str]=None
    due_date_dt: Optional[datetime.date]=None
    created_at_dt: Optional[Any]=None


class ReadTasks(BaseModel):
    project_id: Optional[int]=None
    assigned_to_id: Optional[int]=None
    title: Optional[str]=None
    status: Optional[str]=None
    due_date_dt: Optional[datetime.date]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Comments(BaseModel):
    task_id: Optional[int]=None
    user_id: Optional[int]=None
    content: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadComments(BaseModel):
    task_id: Optional[int]=None
    user_id: Optional[int]=None
    content: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PutProjectsId(BaseModel):
    id: int = Field(...)
    created_by_id: Optional[int]=None
    name: Optional[str]=None
    status: Optional[str]=None
    due_date_dt: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostTasks(BaseModel):
    project_id: Optional[int]=None
    assigned_to_id: Optional[int]=None
    title: Optional[str]=None
    status: Optional[str]=None
    due_date_dt: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostComments(BaseModel):
    task_id: Optional[int]=None
    user_id: Optional[int]=None
    content: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    username: Optional[str]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostProjects(BaseModel):
    created_by_id: Optional[int]=None
    name: Optional[str]=None
    status: Optional[str]=None
    due_date_dt: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutCommentsId(BaseModel):
    id: int = Field(...)
    task_id: Optional[int]=None
    user_id: Optional[int]=None
    content: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutTasksId(BaseModel):
    id: int = Field(...)
    project_id: Optional[int]=None
    assigned_to_id: Optional[int]=None
    title: Optional[str]=None
    status: Optional[str]=None
    due_date_dt: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: int = Field(...)
    username: Optional[str]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetProjectsIdQueryParams(BaseModel):
    """Query parameter validation for get_projects_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProjectsIdQueryParams(BaseModel):
    """Query parameter validation for delete_projects_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetTasksIdQueryParams(BaseModel):
    """Query parameter validation for get_tasks_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetCommentsIdQueryParams(BaseModel):
    """Query parameter validation for get_comments_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteCommentsIdQueryParams(BaseModel):
    """Query parameter validation for delete_comments_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTasksIdQueryParams(BaseModel):
    """Query parameter validation for delete_tasks_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
