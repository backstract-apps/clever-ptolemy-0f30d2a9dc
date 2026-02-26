from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    if not date_string.strip():
        return datetime.now()
    from fastapi import HTTPException

    # ISO format with timezone handling
    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            pass
    # supported datetime formats
    formats_to_try = [
        "%Y-%m-%dT%H:%M:%S.%f",
        "%Y-%m-%dT%H:%M:%S",
        "%Y-%m-%d %H:%M:%S.%f",
        "%Y-%m-%d %H:%M:%S",
        "%Y-%m-%d",
        "%d-%m-%YT%H:%M:%S",
        "%d-%m-%Y %H:%M:%S",
        "%d-%m-%Y",
    ]
    for fmt in formats_to_try:
        try:
            return datetime.strptime(date_string, fmt)
        except ValueError:
            continue

    raise HTTPException(
        status_code=422,
        detail=f"Improper format in datetime: {date_string}. Expected formats: ISO 8601, YYYY-MM-DD [HH:MM:SS[.ffffff]], or DD-MM-YYYY [HH:MM:SS]",
    )


async def get_donation_matches_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.DonationMatches)
    query = query.filter(and_(models.DonationMatches.id == id))

    donation_matches_one = query.first()

    donation_matches_one = (
        (
            donation_matches_one.to_dict()
            if hasattr(donation_matches_one, "to_dict")
            else vars(donation_matches_one)
        )
        if donation_matches_one
        else donation_matches_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"donation_matches_one": donation_matches_one},
    }
    return res


async def get_messages(request: Request, db: Session):

    query = db.query(models.Messages)

    messages_all = query.all()
    messages_all = (
        [new_data.to_dict() for new_data in messages_all]
        if messages_all
        else messages_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"messages_all": messages_all},
    }
    return res


async def put_donation_matches_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutDonationMatchesId,
):
    id: Union[int, float] = raw_data.id
    request_id: Union[int, float] = raw_data.request_id
    donor_id: Union[int, float] = raw_data.donor_id
    status: str = raw_data.status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.DonationMatches)
    query = query.filter(and_(models.DonationMatches.id == id))
    donation_matches_edited_record = query.first()

    if donation_matches_edited_record:
        for key, value in {
            "id": id,
            "status": status,
            "donor_id": donor_id,
            "request_id": request_id,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(donation_matches_edited_record, key, value)

        db.commit()

        # db.refresh(donation_matches_edited_record)

        donation_matches_edited_record = (
            donation_matches_edited_record.to_dict()
            if hasattr(donation_matches_edited_record, "to_dict")
            else vars(donation_matches_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"donation_matches_edited_record": donation_matches_edited_record},
    }
    return res


async def delete_donation_matches_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.DonationMatches)
    query = query.filter(and_(models.DonationMatches.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        donation_matches_deleted = record_to_delete.to_dict()
    else:
        donation_matches_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"donation_matches_deleted": donation_matches_deleted},
    }
    return res


async def get_users_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def post_users(
    request: Request,
    db: Session,
    raw_data: schemas.PostUsers,
):
    email: str = raw_data.email
    password: str = raw_data.password
    blood_type: str = raw_data.blood_type
    last_donation_dt: str = convert_to_datetime(raw_data.last_donation_dt)
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "email": email,
        "password": password,
        "blood_type": blood_type,
        "created_at_dt": created_at_dt,
        "last_donation_dt": last_donation_dt,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    # db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def put_users_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutUsersId,
):
    id: Union[int, float] = raw_data.id
    email: str = raw_data.email
    password: str = raw_data.password
    blood_type: str = raw_data.blood_type
    last_donation_dt: str = convert_to_datetime(raw_data.last_donation_dt)
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "password": password,
            "blood_type": blood_type,
            "created_at_dt": created_at_dt,
            "last_donation_dt": last_donation_dt,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()

        # db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def delete_users_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def get_blood_requests_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.BloodRequests)
    query = query.filter(and_(models.BloodRequests.id == id))

    blood_requests_one = query.first()

    blood_requests_one = (
        (
            blood_requests_one.to_dict()
            if hasattr(blood_requests_one, "to_dict")
            else vars(blood_requests_one)
        )
        if blood_requests_one
        else blood_requests_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"blood_requests_one": blood_requests_one},
    }
    return res


async def post_blood_requests(
    request: Request,
    db: Session,
    raw_data: schemas.PostBloodRequests,
):
    requester_id: Union[int, float] = raw_data.requester_id
    blood_type_needed: str = raw_data.blood_type_needed
    hospital_name: str = raw_data.hospital_name
    latitude: float = raw_data.latitude
    longitude: float = raw_data.longitude
    doc_url: str = raw_data.doc_url
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "doc_url": doc_url,
        "latitude": latitude,
        "longitude": longitude,
        "requester_id": requester_id,
        "created_at_dt": created_at_dt,
        "hospital_name": hospital_name,
        "blood_type_needed": blood_type_needed,
    }
    new_blood_requests = models.BloodRequests(**record_to_be_added)
    db.add(new_blood_requests)
    db.commit()
    # db.refresh(new_blood_requests)
    blood_requests_inserted_record = new_blood_requests.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"blood_requests_inserted_record": blood_requests_inserted_record},
    }
    return res


async def put_blood_requests_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutBloodRequestsId,
):
    id: Union[int, float] = raw_data.id
    requester_id: Union[int, float] = raw_data.requester_id
    blood_type_needed: str = raw_data.blood_type_needed
    hospital_name: str = raw_data.hospital_name
    latitude: float = raw_data.latitude
    longitude: float = raw_data.longitude
    doc_url: str = raw_data.doc_url
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.BloodRequests)
    query = query.filter(and_(models.BloodRequests.id == id))
    blood_requests_edited_record = query.first()

    if blood_requests_edited_record:
        for key, value in {
            "id": id,
            "doc_url": doc_url,
            "latitude": latitude,
            "longitude": longitude,
            "requester_id": requester_id,
            "created_at_dt": created_at_dt,
            "hospital_name": hospital_name,
            "blood_type_needed": blood_type_needed,
        }.items():
            setattr(blood_requests_edited_record, key, value)

        db.commit()

        # db.refresh(blood_requests_edited_record)

        blood_requests_edited_record = (
            blood_requests_edited_record.to_dict()
            if hasattr(blood_requests_edited_record, "to_dict")
            else vars(blood_requests_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"blood_requests_edited_record": blood_requests_edited_record},
    }
    return res


async def delete_blood_requests_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.BloodRequests)
    query = query.filter(and_(models.BloodRequests.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        blood_requests_deleted = record_to_delete.to_dict()
    else:
        blood_requests_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"blood_requests_deleted": blood_requests_deleted},
    }
    return res


async def post_messages(
    request: Request,
    db: Session,
    raw_data: schemas.PostMessages,
):
    match_id: Union[int, float] = raw_data.match_id
    sender_id: Union[int, float] = raw_data.sender_id
    content: str = raw_data.content
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "content": content,
        "match_id": match_id,
        "sender_id": sender_id,
        "created_at_dt": created_at_dt,
    }
    new_messages = models.Messages(**record_to_be_added)
    db.add(new_messages)
    db.commit()
    # db.refresh(new_messages)
    messages_inserted_record = new_messages.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"messages_inserted_record": messages_inserted_record},
    }
    return res


async def delete_messages_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Messages)
    query = query.filter(and_(models.Messages.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        messages_deleted = record_to_delete.to_dict()
    else:
        messages_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"messages_deleted": messages_deleted},
    }
    return res


async def get_donation_matches(request: Request, db: Session):

    query = db.query(models.DonationMatches)

    donation_matches_all = query.all()
    donation_matches_all = (
        [new_data.to_dict() for new_data in donation_matches_all]
        if donation_matches_all
        else donation_matches_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"donation_matches_all": donation_matches_all},
    }
    return res


async def get_users(request: Request, db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def get_messages_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Messages)
    query = query.filter(and_(models.Messages.id == id))

    messages_one = query.first()

    messages_one = (
        (
            messages_one.to_dict()
            if hasattr(messages_one, "to_dict")
            else vars(messages_one)
        )
        if messages_one
        else messages_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"messages_one": messages_one},
    }
    return res


async def post_donation_matches(
    request: Request,
    db: Session,
    raw_data: schemas.PostDonationMatches,
):
    request_id: Union[int, float] = raw_data.request_id
    donor_id: Union[int, float] = raw_data.donor_id
    status: str = raw_data.status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "status": status,
        "donor_id": donor_id,
        "request_id": request_id,
        "created_at_dt": created_at_dt,
    }
    new_donation_matches = models.DonationMatches(**record_to_be_added)
    db.add(new_donation_matches)
    db.commit()
    # db.refresh(new_donation_matches)
    donation_matches_inserted_record = new_donation_matches.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"donation_matches_inserted_record": donation_matches_inserted_record},
    }
    return res


async def put_messages_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutMessagesId,
):
    id: Union[int, float] = raw_data.id
    match_id: Union[int, float] = raw_data.match_id
    sender_id: Union[int, float] = raw_data.sender_id
    content: str = raw_data.content
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Messages)
    query = query.filter(and_(models.Messages.id == id))
    messages_edited_record = query.first()

    if messages_edited_record:
        for key, value in {
            "id": id,
            "content": content,
            "match_id": match_id,
            "sender_id": sender_id,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(messages_edited_record, key, value)

        db.commit()

        # db.refresh(messages_edited_record)

        messages_edited_record = (
            messages_edited_record.to_dict()
            if hasattr(messages_edited_record, "to_dict")
            else vars(messages_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"messages_edited_record": messages_edited_record},
    }
    return res


async def get_blood_requests(request: Request, db: Session):

    query = db.query(models.BloodRequests)

    blood_requests_all = query.all()
    blood_requests_all = (
        [new_data.to_dict() for new_data in blood_requests_all]
        if blood_requests_all
        else blood_requests_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"blood_requests_all": blood_requests_all},
    }
    return res
