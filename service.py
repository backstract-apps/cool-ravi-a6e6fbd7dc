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
    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                return datetime.now()
    else:
        # Try to determine format based on first segment
        parts = date_string.split("-")
        if len(parts[0]) == 4:
            # Likely YYYY-MM-DD format
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        # Try DD-MM-YYYY format
        try:
            return datetime.strptime(date_string, "%d-%m-%Y")
        except ValueError:
            return datetime.now()

        # Fallback: try YYYY-MM-DD if not already tried
        if len(parts[0]) != 4:
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        return datetime.now()


async def post_mayson_request_logger(
    request: Request,
    db: Session,
    raw_data: schemas.PostMaysonRequestLogger,
):
    ts_utc: datetime.datetime = raw_data.ts_utc
    method: str = raw_data.method
    path: str = raw_data.path
    status_code: Union[int, float] = raw_data.status_code
    duration_ms: str = raw_data.duration_ms
    client_ip: str = raw_data.client_ip
    user_agent: str = raw_data.user_agent
    content_length: Union[int, float] = raw_data.content_length
    style: str = raw_data.style
    message: str = raw_data.message

    record_to_be_added = {
        "path": path,
        "style": style,
        "method": method,
        "ts_utc": ts_utc,
        "message": message,
        "client_ip": client_ip,
        "user_agent": user_agent,
        "duration_ms": duration_ms,
        "status_code": status_code,
        "content_length": content_length,
    }
    new_mayson_request_logger = models.MaysonRequestLogger(**record_to_be_added)
    db.add(new_mayson_request_logger)
    db.commit()
    db.refresh(new_mayson_request_logger)
    mayson_request_logger_inserted_record = new_mayson_request_logger.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "mayson_request_logger_inserted_record": mayson_request_logger_inserted_record
        },
    }
    return res


async def get_mayson_request_logger(request: Request, db: Session):

    query = db.query(models.MaysonRequestLogger)

    mayson_request_logger_all = query.all()
    mayson_request_logger_all = (
        [new_data.to_dict() for new_data in mayson_request_logger_all]
        if mayson_request_logger_all
        else mayson_request_logger_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"mayson_request_logger_all": mayson_request_logger_all},
    }
    return res


async def get_table_one_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.TableOne)
    query = query.filter(and_(models.TableOne.id == id))

    table_one_one = query.first()

    table_one_one = (
        (
            table_one_one.to_dict()
            if hasattr(table_one_one, "to_dict")
            else vars(table_one_one)
        )
        if table_one_one
        else table_one_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"table_one_one": table_one_one},
    }
    return res


async def put_table_one_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutTableOneId,
):
    id: Union[int, float] = raw_data.id
    col1: str = raw_data.col1
    col2: str = raw_data.col2
    col3: str = raw_data.col3

    query = db.query(models.TableOne)
    query = query.filter(and_(models.TableOne.id == id))
    table_one_edited_record = query.first()

    if table_one_edited_record:
        for key, value in {"id": id, "col1": col1, "col2": col2, "col3": col3}.items():
            setattr(table_one_edited_record, key, value)

        db.commit()

        db.refresh(table_one_edited_record)

        table_one_edited_record = (
            table_one_edited_record.to_dict()
            if hasattr(table_one_edited_record, "to_dict")
            else vars(table_one_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"table_one_edited_record": table_one_edited_record},
    }
    return res


async def get_table_three_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.TableThree)
    query = query.filter(and_(models.TableThree.id == id))

    table_three_one = query.first()

    table_three_one = (
        (
            table_three_one.to_dict()
            if hasattr(table_three_one, "to_dict")
            else vars(table_three_one)
        )
        if table_three_one
        else table_three_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"table_three_one": table_three_one},
    }
    return res


async def put_table_two_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutTableTwoId,
):
    id: Union[int, float] = raw_data.id
    col1: str = raw_data.col1
    col2: str = raw_data.col2
    col3: str = raw_data.col3

    query = db.query(models.TableTwo)
    query = query.filter(and_(models.TableTwo.id == id))
    table_two_edited_record = query.first()

    if table_two_edited_record:
        for key, value in {"id": id, "col1": col1, "col2": col2, "col3": col3}.items():
            setattr(table_two_edited_record, key, value)

        db.commit()

        db.refresh(table_two_edited_record)

        table_two_edited_record = (
            table_two_edited_record.to_dict()
            if hasattr(table_two_edited_record, "to_dict")
            else vars(table_two_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"table_two_edited_record": table_two_edited_record},
    }
    return res


async def delete_table_two_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.TableTwo)
    query = query.filter(and_(models.TableTwo.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        table_two_deleted = record_to_delete.to_dict()
    else:
        table_two_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"table_two_deleted": table_two_deleted},
    }
    return res


async def post_table_three(
    request: Request,
    db: Session,
    raw_data: schemas.PostTableThree,
):
    col1: str = raw_data.col1
    col2: str = raw_data.col2
    col3: str = raw_data.col3

    record_to_be_added = {"col1": col1, "col2": col2, "col3": col3}
    new_table_three = models.TableThree(**record_to_be_added)
    db.add(new_table_three)
    db.commit()
    db.refresh(new_table_three)
    table_three_inserted_record = new_table_three.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"table_three_inserted_record": table_three_inserted_record},
    }
    return res


async def put_table_three_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutTableThreeId,
):
    id: Union[int, float] = raw_data.id
    col1: str = raw_data.col1
    col2: str = raw_data.col2
    col3: str = raw_data.col3

    query = db.query(models.TableThree)
    query = query.filter(and_(models.TableThree.id == id))
    table_three_edited_record = query.first()

    if table_three_edited_record:
        for key, value in {"id": id, "col1": col1, "col2": col2, "col3": col3}.items():
            setattr(table_three_edited_record, key, value)

        db.commit()

        db.refresh(table_three_edited_record)

        table_three_edited_record = (
            table_three_edited_record.to_dict()
            if hasattr(table_three_edited_record, "to_dict")
            else vars(table_three_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"table_three_edited_record": table_three_edited_record},
    }
    return res


async def delete_table_three_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.TableThree)
    query = query.filter(and_(models.TableThree.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        table_three_deleted = record_to_delete.to_dict()
    else:
        table_three_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"table_three_deleted": table_three_deleted},
    }
    return res


async def get_table_two(request: Request, db: Session):

    query = db.query(models.TableTwo)

    table_two_all = query.all()
    table_two_all = (
        [new_data.to_dict() for new_data in table_two_all]
        if table_two_all
        else table_two_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"table_two_all": table_two_all},
    }
    return res


async def post_table_one(
    request: Request,
    db: Session,
    raw_data: schemas.PostTableOne,
):
    col1: str = raw_data.col1
    col2: str = raw_data.col2
    col3: str = raw_data.col3

    record_to_be_added = {"col1": col1, "col2": col2, "col3": col3}
    new_table_one = models.TableOne(**record_to_be_added)
    db.add(new_table_one)
    db.commit()
    db.refresh(new_table_one)
    table_one_inserted_record = new_table_one.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"table_one_inserted_record": table_one_inserted_record},
    }
    return res


async def get_table_one(request: Request, db: Session):

    query = db.query(models.TableOne)

    table_one_all = query.all()
    table_one_all = (
        [new_data.to_dict() for new_data in table_one_all]
        if table_one_all
        else table_one_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"table_one_all": table_one_all},
    }
    return res


async def put_mayson_request_logger_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutMaysonRequestLoggerId,
):
    id: Union[int, float] = raw_data.id
    ts_utc: datetime.datetime = raw_data.ts_utc
    method: str = raw_data.method
    path: str = raw_data.path
    status_code: Union[int, float] = raw_data.status_code
    duration_ms: str = raw_data.duration_ms
    client_ip: str = raw_data.client_ip
    user_agent: str = raw_data.user_agent
    content_length: Union[int, float] = raw_data.content_length
    style: str = raw_data.style
    message: str = raw_data.message

    query = db.query(models.MaysonRequestLogger)
    query = query.filter(and_(models.MaysonRequestLogger.id == id))
    mayson_request_logger_edited_record = query.first()

    if mayson_request_logger_edited_record:
        for key, value in {
            "id": id,
            "path": path,
            "style": style,
            "method": method,
            "ts_utc": ts_utc,
            "message": message,
            "client_ip": client_ip,
            "user_agent": user_agent,
            "duration_ms": duration_ms,
            "status_code": status_code,
            "content_length": content_length,
        }.items():
            setattr(mayson_request_logger_edited_record, key, value)

        db.commit()

        db.refresh(mayson_request_logger_edited_record)

        mayson_request_logger_edited_record = (
            mayson_request_logger_edited_record.to_dict()
            if hasattr(mayson_request_logger_edited_record, "to_dict")
            else vars(mayson_request_logger_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "mayson_request_logger_edited_record": mayson_request_logger_edited_record
        },
    }
    return res


async def delete_table_one_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.TableOne)
    query = query.filter(and_(models.TableOne.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        table_one_deleted = record_to_delete.to_dict()
    else:
        table_one_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"table_one_deleted": table_one_deleted},
    }
    return res


async def get_mayson_request_logger_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.MaysonRequestLogger)
    query = query.filter(and_(models.MaysonRequestLogger.id == id))

    mayson_request_logger_one = query.first()

    mayson_request_logger_one = (
        (
            mayson_request_logger_one.to_dict()
            if hasattr(mayson_request_logger_one, "to_dict")
            else vars(mayson_request_logger_one)
        )
        if mayson_request_logger_one
        else mayson_request_logger_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"mayson_request_logger_one": mayson_request_logger_one},
    }
    return res


async def post_table_two(
    request: Request,
    db: Session,
    raw_data: schemas.PostTableTwo,
):
    col1: str = raw_data.col1
    col2: str = raw_data.col2
    col3: str = raw_data.col3

    record_to_be_added = {"col1": col1, "col2": col2, "col3": col3}
    new_table_two = models.TableTwo(**record_to_be_added)
    db.add(new_table_two)
    db.commit()
    db.refresh(new_table_two)
    table_two_inserted_record = new_table_two.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"table_two_inserted_record": table_two_inserted_record},
    }
    return res


async def get_table_two_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.TableTwo)
    query = query.filter(and_(models.TableTwo.id == id))

    table_two_one = query.first()

    table_two_one = (
        (
            table_two_one.to_dict()
            if hasattr(table_two_one, "to_dict")
            else vars(table_two_one)
        )
        if table_two_one
        else table_two_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"table_two_one": table_two_one},
    }
    return res


async def delete_mayson_request_logger_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.MaysonRequestLogger)
    query = query.filter(and_(models.MaysonRequestLogger.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        mayson_request_logger_deleted = record_to_delete.to_dict()
    else:
        mayson_request_logger_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"mayson_request_logger_deleted": mayson_request_logger_deleted},
    }
    return res


async def get_table_three(request: Request, db: Session):

    query = db.query(models.TableThree)

    table_three_all = query.all()
    table_three_all = (
        [new_data.to_dict() for new_data in table_three_all]
        if table_three_all
        else table_three_all
    )

    import jwt

    secret_key = """-----BEGIN PRIVATE KEY-----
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
EO4ObjGn1D+P533cqMyHB3HKxF6M2Q==
-----END PRIVATE KEY-----"""
    bs_jwt_payload = {
        "exp": int(datetime.datetime.now(datetime.timezone.utc).timestamp() + 2121),
        "data": table_three_all,
    }

    customerId = jwt.encode(bs_jwt_payload, secret_key, algorithm="HS256")

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"table_three_all": table_three_all},
    }
    return res
