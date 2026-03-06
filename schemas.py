from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Users(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    username: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    username: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Trips(BaseModel):
    owner_user_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    destination_city: Optional[str]=None
    start_date_dt: Optional[datetime.date]=None
    total_budget: Optional[float]=None
    created_at_dt: Optional[Any]=None


class ReadTrips(BaseModel):
    owner_user_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    destination_city: Optional[str]=None
    start_date_dt: Optional[datetime.date]=None
    total_budget: Optional[float]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class ItineraryItems(BaseModel):
    trip_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    item_type: Optional[str]=None
    start_time_dt: Optional[Any]=None
    location_coords: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadItineraryItems(BaseModel):
    trip_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    item_type: Optional[str]=None
    start_time_dt: Optional[Any]=None
    location_coords: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class ItemBookings(BaseModel):
    item_id: Optional[Union[int, float]]=None
    confirmation_code: Optional[str]=None
    vendor_name: Optional[str]=None
    document_url: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadItemBookings(BaseModel):
    item_id: Optional[Union[int, float]]=None
    confirmation_code: Optional[str]=None
    vendor_name: Optional[str]=None
    document_url: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class TripCollaborators(BaseModel):
    trip_id: int
    user_id: int
    role: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadTripCollaborators(BaseModel):
    trip_id: int
    user_id: int
    role: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PutItemBookingsId(BaseModel):
    id: Union[int, float] = Field(...)
    item_id: Optional[Union[int, float]]=None
    confirmation_code: Optional[str]=None
    vendor_name: Optional[str]=None
    document_url: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostTrips(BaseModel):
    owner_user_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    destination_city: Optional[str]=None
    start_date_dt: Optional[Any]=None
    total_budget: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostItineraryItems(BaseModel):
    trip_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    item_type: Optional[str]=None
    start_time_dt: Optional[str]=None
    location_coords: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutItineraryItemsId(BaseModel):
    id: Union[int, float] = Field(...)
    trip_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    item_type: Optional[str]=None
    start_time_dt: Optional[str]=None
    location_coords: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostItemBookings(BaseModel):
    item_id: Optional[Union[int, float]]=None
    confirmation_code: Optional[str]=None
    vendor_name: Optional[str]=None
    document_url: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Union[int, float] = Field(...)
    email: Optional[str]=None
    password_hash: Optional[str]=None
    username: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutTripCollaboratorsTripId(BaseModel):
    trip_id: Union[int, float] = Field(...)
    user_id: Union[int, float] = Field(...)
    role: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutTripsId(BaseModel):
    id: Union[int, float] = Field(...)
    owner_user_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    destination_city: Optional[str]=None
    start_date_dt: Optional[Any]=None
    total_budget: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostTripCollaborators(BaseModel):
    trip_id: Union[int, float] = Field(...)
    user_id: Union[int, float] = Field(...)
    role: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    username: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetItineraryItemsIdQueryParams(BaseModel):
    """Query parameter validation for get_itinerary_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteItineraryItemsIdQueryParams(BaseModel):
    """Query parameter validation for delete_itinerary_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteItemBookingsIdQueryParams(BaseModel):
    """Query parameter validation for delete_item_bookings_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTripsIdQueryParams(BaseModel):
    """Query parameter validation for delete_trips_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTripCollaboratorsTripIdQueryParams(BaseModel):
    """Query parameter validation for delete_trip_collaborators_trip_id"""
    trip_id: Optional[Union[int, float]] = Field(None)

    class Config:
        populate_by_name = True


class GetTripCollaboratorsTripIdQueryParams(BaseModel):
    """Query parameter validation for get_trip_collaborators_trip_id"""
    trip_id: Optional[Union[int, float]] = Field(None)

    class Config:
        populate_by_name = True


class GetItemBookingsIdQueryParams(BaseModel):
    """Query parameter validation for get_item_bookings_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
