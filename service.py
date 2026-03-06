from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException, status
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


async def get_trip_collaborators(request: Request, db: Session):

    query = db.query(models.TripCollaborators)

    trip_collaborators_all = query.all()
    trip_collaborators_all = (
        [new_data.to_dict() for new_data in trip_collaborators_all]
        if trip_collaborators_all
        else trip_collaborators_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"trip_collaborators_all": trip_collaborators_all},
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


async def get_item_bookings(request: Request, db: Session):

    query = db.query(models.ItemBookings)

    item_bookings_all = query.all()
    item_bookings_all = (
        [new_data.to_dict() for new_data in item_bookings_all]
        if item_bookings_all
        else item_bookings_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"item_bookings_all": item_bookings_all},
    }
    return res


async def get_trips_id(request: Request, db: Session):

    query = db.query(models.Trips)
    query = query.filter(and_(models.Trips.id == id))

    trips_one = query.first()

    trips_one = (
        (trips_one.to_dict() if hasattr(trips_one, "to_dict") else vars(trips_one))
        if trips_one
        else trips_one
    )

    query = db.query(models.Trips)
    query = query.filter(and_(models.Trips.id == id))

    trips_one = query.first()

    trips_one = (
        (trips_one.to_dict() if hasattr(trips_one, "to_dict") else vars(trips_one))
        if trips_one
        else trips_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"trips_one": trips_one},
    }
    return res


async def get_trips(request: Request, db: Session):

    query = db.query(models.Trips)

    trips_all = query.all()
    trips_all = (
        [new_data.to_dict() for new_data in trips_all] if trips_all else trips_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"trips_all": trips_all},
    }
    return res


async def get_itinerary_items(request: Request, db: Session):

    query = db.query(models.ItineraryItems)

    itinerary_items_all = query.all()
    itinerary_items_all = (
        [new_data.to_dict() for new_data in itinerary_items_all]
        if itinerary_items_all
        else itinerary_items_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"itinerary_items_all": itinerary_items_all},
    }
    return res


async def put_item_bookings_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutItemBookingsId,
):
    id: Union[int, float] = raw_data.id
    item_id: Union[int, float] = raw_data.item_id
    confirmation_code: str = raw_data.confirmation_code
    vendor_name: str = raw_data.vendor_name
    document_url: str = raw_data.document_url
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.ItemBookings)
    query = query.filter(and_(models.ItemBookings.id == id))
    item_bookings_edited_record = query.first()

    if item_bookings_edited_record:
        for key, value in {
            "id": id,
            "item_id": item_id,
            "vendor_name": vendor_name,
            "document_url": document_url,
            "created_at_dt": created_at_dt,
            "confirmation_code": confirmation_code,
        }.items():
            setattr(item_bookings_edited_record, key, value)

        db.commit()

        # db.refresh(item_bookings_edited_record)

        item_bookings_edited_record = (
            item_bookings_edited_record.to_dict()
            if hasattr(item_bookings_edited_record, "to_dict")
            else vars(item_bookings_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"item_bookings_edited_record": item_bookings_edited_record},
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


async def get_itinerary_items_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.ItineraryItems)
    query = query.filter(and_(models.ItineraryItems.id == id))

    itinerary_items_one = query.first()

    itinerary_items_one = (
        (
            itinerary_items_one.to_dict()
            if hasattr(itinerary_items_one, "to_dict")
            else vars(itinerary_items_one)
        )
        if itinerary_items_one
        else itinerary_items_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"itinerary_items_one": itinerary_items_one},
    }
    return res


async def post_trips(
    request: Request,
    db: Session,
    raw_data: schemas.PostTrips,
):
    owner_user_id: Union[int, float] = raw_data.owner_user_id
    title: str = raw_data.title
    destination_city: str = raw_data.destination_city
    start_date_dt: datetime.date = convert_to_datetime(raw_data.start_date_dt)
    total_budget: float = raw_data.total_budget
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "title": title,
        "total_budget": total_budget,
        "created_at_dt": created_at_dt,
        "owner_user_id": owner_user_id,
        "start_date_dt": start_date_dt,
        "destination_city": destination_city,
    }
    new_trips = models.Trips(**record_to_be_added)
    db.add(new_trips)
    db.commit()
    # db.refresh(new_trips)
    trips_inserted_record = new_trips.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"trips_inserted_record": trips_inserted_record},
    }
    return res


async def post_itinerary_items(
    request: Request,
    db: Session,
    raw_data: schemas.PostItineraryItems,
):
    trip_id: Union[int, float] = raw_data.trip_id
    title: str = raw_data.title
    item_type: str = raw_data.item_type
    start_time_dt: str = convert_to_datetime(raw_data.start_time_dt)
    location_coords: str = raw_data.location_coords
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "title": title,
        "trip_id": trip_id,
        "item_type": item_type,
        "created_at_dt": created_at_dt,
        "start_time_dt": start_time_dt,
        "location_coords": location_coords,
    }
    new_itinerary_items = models.ItineraryItems(**record_to_be_added)
    db.add(new_itinerary_items)
    db.commit()
    # db.refresh(new_itinerary_items)
    itinerary_items_inserted_record = new_itinerary_items.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"itinerary_items_inserted_record": itinerary_items_inserted_record},
    }
    return res


async def put_itinerary_items_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutItineraryItemsId,
):
    id: Union[int, float] = raw_data.id
    trip_id: Union[int, float] = raw_data.trip_id
    title: str = raw_data.title
    item_type: str = raw_data.item_type
    start_time_dt: str = convert_to_datetime(raw_data.start_time_dt)
    location_coords: str = raw_data.location_coords
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.ItineraryItems)
    query = query.filter(and_(models.ItineraryItems.id == id))
    itinerary_items_edited_record = query.first()

    if itinerary_items_edited_record:
        for key, value in {
            "id": id,
            "title": title,
            "trip_id": trip_id,
            "item_type": item_type,
            "created_at_dt": created_at_dt,
            "start_time_dt": start_time_dt,
            "location_coords": location_coords,
        }.items():
            setattr(itinerary_items_edited_record, key, value)

        db.commit()

        # db.refresh(itinerary_items_edited_record)

        itinerary_items_edited_record = (
            itinerary_items_edited_record.to_dict()
            if hasattr(itinerary_items_edited_record, "to_dict")
            else vars(itinerary_items_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"itinerary_items_edited_record": itinerary_items_edited_record},
    }
    return res


async def post_item_bookings(
    request: Request,
    db: Session,
    raw_data: schemas.PostItemBookings,
):
    item_id: Union[int, float] = raw_data.item_id
    confirmation_code: str = raw_data.confirmation_code
    vendor_name: str = raw_data.vendor_name
    document_url: str = raw_data.document_url
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "item_id": item_id,
        "vendor_name": vendor_name,
        "document_url": document_url,
        "created_at_dt": created_at_dt,
        "confirmation_code": confirmation_code,
    }
    new_item_bookings = models.ItemBookings(**record_to_be_added)
    db.add(new_item_bookings)
    db.commit()
    # db.refresh(new_item_bookings)
    item_bookings_inserted_record = new_item_bookings.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"item_bookings_inserted_record": item_bookings_inserted_record},
    }
    return res


async def delete_itinerary_items_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.ItineraryItems)
    query = query.filter(and_(models.ItineraryItems.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        itinerary_items_deleted = record_to_delete.to_dict()
    else:
        itinerary_items_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"itinerary_items_deleted": itinerary_items_deleted},
    }
    return res


async def delete_item_bookings_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.ItemBookings)
    query = query.filter(and_(models.ItemBookings.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        item_bookings_deleted = record_to_delete.to_dict()
    else:
        item_bookings_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"item_bookings_deleted": item_bookings_deleted},
    }
    return res


async def delete_trips_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Trips)
    query = query.filter(and_(models.Trips.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        trips_deleted = record_to_delete.to_dict()
    else:
        trips_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"trips_deleted": trips_deleted},
    }
    return res


async def put_users_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutUsersId,
):
    id: Union[int, float] = raw_data.id
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    username: str = raw_data.username
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "username": username,
            "created_at_dt": created_at_dt,
            "password_hash": password_hash,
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


async def put_trip_collaborators_trip_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutTripCollaboratorsTripId,
):
    trip_id: Union[int, float] = raw_data.trip_id
    user_id: Union[int, float] = raw_data.user_id
    role: str = raw_data.role
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.TripCollaborators)
    query = query.filter(and_(models.TripCollaborators.trip_id == trip_id))
    trip_collaborators_edited_record = query.first()

    if trip_collaborators_edited_record:
        for key, value in {
            "role": role,
            "trip_id": trip_id,
            "user_id": user_id,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(trip_collaborators_edited_record, key, value)

        db.commit()

        # db.refresh(trip_collaborators_edited_record)

        trip_collaborators_edited_record = (
            trip_collaborators_edited_record.to_dict()
            if hasattr(trip_collaborators_edited_record, "to_dict")
            else vars(trip_collaborators_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"trip_collaborators_edited_record": trip_collaborators_edited_record},
    }
    return res


async def put_trips_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutTripsId,
):
    id: Union[int, float] = raw_data.id
    owner_user_id: Union[int, float] = raw_data.owner_user_id
    title: str = raw_data.title
    destination_city: str = raw_data.destination_city
    start_date_dt: datetime.date = convert_to_datetime(raw_data.start_date_dt)
    total_budget: float = raw_data.total_budget
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Trips)
    query = query.filter(and_(models.Trips.id == id))
    trips_edited_record = query.first()

    if trips_edited_record:
        for key, value in {
            "id": id,
            "title": title,
            "total_budget": total_budget,
            "created_at_dt": created_at_dt,
            "owner_user_id": owner_user_id,
            "start_date_dt": start_date_dt,
            "destination_city": destination_city,
        }.items():
            setattr(trips_edited_record, key, value)

        db.commit()

        # db.refresh(trips_edited_record)

        trips_edited_record = (
            trips_edited_record.to_dict()
            if hasattr(trips_edited_record, "to_dict")
            else vars(trips_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"trips_edited_record": trips_edited_record},
    }
    return res


async def post_trip_collaborators(
    request: Request,
    db: Session,
    raw_data: schemas.PostTripCollaborators,
):
    trip_id: Union[int, float] = raw_data.trip_id
    user_id: Union[int, float] = raw_data.user_id
    role: str = raw_data.role
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "role": role,
        "trip_id": trip_id,
        "user_id": user_id,
        "created_at_dt": created_at_dt,
    }
    new_trip_collaborators = models.TripCollaborators(**record_to_be_added)
    db.add(new_trip_collaborators)
    db.commit()
    # db.refresh(new_trip_collaborators)
    trip_collaborators_inserted_record = new_trip_collaborators.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "trip_collaborators_inserted_record": trip_collaborators_inserted_record
        },
    }
    return res


async def delete_trip_collaborators_trip_id(
    request: Request, db: Session, trip_id: Union[int, float]
):

    query = db.query(models.TripCollaborators)
    query = query.filter(and_(models.TripCollaborators.trip_id == trip_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        trip_collaborators_deleted = record_to_delete.to_dict()
    else:
        trip_collaborators_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"trip_collaborators_deleted": trip_collaborators_deleted},
    }
    return res


async def get_trip_collaborators_trip_id(
    request: Request, db: Session, trip_id: Union[int, float]
):

    query = db.query(models.TripCollaborators)
    query = query.filter(and_(models.TripCollaborators.trip_id == trip_id))

    trip_collaborators_one = query.first()

    trip_collaborators_one = (
        (
            trip_collaborators_one.to_dict()
            if hasattr(trip_collaborators_one, "to_dict")
            else vars(trip_collaborators_one)
        )
        if trip_collaborators_one
        else trip_collaborators_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"trip_collaborators_one": trip_collaborators_one},
    }
    return res


async def get_item_bookings_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.ItemBookings)
    query = query.filter(and_(models.ItemBookings.id == id))

    item_bookings_one = query.first()

    item_bookings_one = (
        (
            item_bookings_one.to_dict()
            if hasattr(item_bookings_one, "to_dict")
            else vars(item_bookings_one)
        )
        if item_bookings_one
        else item_bookings_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"item_bookings_one": item_bookings_one},
    }
    return res


async def post_users(
    request: Request,
    db: Session,
    raw_data: schemas.PostUsers,
):
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    username: str = raw_data.username
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "email": email,
        "username": username,
        "created_at_dt": created_at_dt,
        "password_hash": password_hash,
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
