from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Users(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    blood_type: Optional[str]=None
    last_donation_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    blood_type: Optional[str]=None
    last_donation_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class BloodRequests(BaseModel):
    requester_id: Optional[Union[int, float]]=None
    blood_type_needed: Optional[str]=None
    hospital_name: Optional[str]=None
    latitude: Optional[float]=None
    longitude: Optional[float]=None
    doc_url: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadBloodRequests(BaseModel):
    requester_id: Optional[Union[int, float]]=None
    blood_type_needed: Optional[str]=None
    hospital_name: Optional[str]=None
    latitude: Optional[float]=None
    longitude: Optional[float]=None
    doc_url: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class DonationMatches(BaseModel):
    request_id: Optional[Union[int, float]]=None
    donor_id: Optional[Union[int, float]]=None
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadDonationMatches(BaseModel):
    request_id: Optional[Union[int, float]]=None
    donor_id: Optional[Union[int, float]]=None
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Messages(BaseModel):
    match_id: Optional[Union[int, float]]=None
    sender_id: Optional[Union[int, float]]=None
    content: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadMessages(BaseModel):
    match_id: Optional[Union[int, float]]=None
    sender_id: Optional[Union[int, float]]=None
    content: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PutDonationMatchesId(BaseModel):
    id: Union[int, float] = Field(...)
    request_id: Optional[Union[int, float]]=None
    donor_id: Optional[Union[int, float]]=None
    status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    blood_type: Optional[str]=None
    last_donation_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Union[int, float] = Field(...)
    email: Optional[str]=None
    password: Optional[str]=None
    blood_type: Optional[str]=None
    last_donation_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostBloodRequests(BaseModel):
    requester_id: Optional[Union[int, float]]=None
    blood_type_needed: Optional[str]=None
    hospital_name: Optional[str]=None
    latitude: Optional[Any]=None
    longitude: Optional[Any]=None
    doc_url: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutBloodRequestsId(BaseModel):
    id: Union[int, float] = Field(...)
    requester_id: Optional[Union[int, float]]=None
    blood_type_needed: Optional[str]=None
    hospital_name: Optional[str]=None
    latitude: Optional[Any]=None
    longitude: Optional[Any]=None
    doc_url: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostMessages(BaseModel):
    match_id: Optional[Union[int, float]]=None
    sender_id: Optional[Union[int, float]]=None
    content: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostDonationMatches(BaseModel):
    request_id: Optional[Union[int, float]]=None
    donor_id: Optional[Union[int, float]]=None
    status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutMessagesId(BaseModel):
    id: Union[int, float] = Field(...)
    match_id: Optional[Union[int, float]]=None
    sender_id: Optional[Union[int, float]]=None
    content: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetDonationMatchesIdQueryParams(BaseModel):
    """Query parameter validation for get_donation_matches_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteDonationMatchesIdQueryParams(BaseModel):
    """Query parameter validation for delete_donation_matches_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetBloodRequestsIdQueryParams(BaseModel):
    """Query parameter validation for get_blood_requests_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteBloodRequestsIdQueryParams(BaseModel):
    """Query parameter validation for delete_blood_requests_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteMessagesIdQueryParams(BaseModel):
    """Query parameter validation for delete_messages_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetMessagesIdQueryParams(BaseModel):
    """Query parameter validation for get_messages_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
