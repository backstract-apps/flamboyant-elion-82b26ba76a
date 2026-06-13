from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class ParkingLots(BaseModel):
    operator_id: Optional[Union[int, float]]=None
    lot_name: str
    address: str
    total_spaces: int
    hourly_rate: float
    operating_hours: Optional[str]=None
    lot_type: Optional[str]=None
    lot_status: Optional[str]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadParkingLots(BaseModel):
    operator_id: Optional[Union[int, float]]=None
    lot_name: str
    address: str
    total_spaces: int
    hourly_rate: float
    operating_hours: Optional[str]=None
    lot_type: Optional[str]=None
    lot_status: Optional[str]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class ParkingSpaces(BaseModel):
    lot_id: Optional[Union[int, float]]=None
    space_number: str
    zone: Optional[str]=None
    space_status: Optional[str]=None
    space_type: Optional[str]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadParkingSpaces(BaseModel):
    lot_id: Optional[Union[int, float]]=None
    space_number: str
    zone: Optional[str]=None
    space_status: Optional[str]=None
    space_type: Optional[str]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Reservations(BaseModel):
    driver_id: Optional[Union[int, float]]=None
    space_id: Optional[Union[int, float]]=None
    start_time_dt: Any
    end_time_dt: Any
    total_fee: Optional[float]=None
    payment_status: Optional[str]=None
    ticket_code: Optional[str]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadReservations(BaseModel):
    driver_id: Optional[Union[int, float]]=None
    space_id: Optional[Union[int, float]]=None
    start_time_dt: Any
    end_time_dt: Any
    total_fee: Optional[float]=None
    payment_status: Optional[str]=None
    ticket_code: Optional[str]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class UserProfiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    full_name: Optional[str]=None
    role: Optional[str]=None
    phone: Optional[str]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadUserProfiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    full_name: Optional[str]=None
    role: Optional[str]=None
    phone: Optional[str]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostUserProfiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    full_name: Optional[str]=None
    role: Optional[str]=None
    phone: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUserProfilesId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Optional[Union[int, float]]=None
    full_name: Optional[str]=None
    role: Optional[str]=None
    phone: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: str = Field(..., max_length=100)
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostParkingSpaces(BaseModel):
    lot_id: Optional[Union[int, float]]=None
    space_number: str = Field(..., max_length=20)
    zone: Optional[str]=None
    space_status: Optional[str]=None
    space_type: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutParkingSpacesId(BaseModel):
    id: str = Field(..., max_length=100)
    lot_id: Optional[Union[int, float]]=None
    space_number: str = Field(..., max_length=20)
    zone: Optional[str]=None
    space_status: Optional[str]=None
    space_type: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostParkingLots(BaseModel):
    operator_id: Optional[Union[int, float]]=None
    lot_name: str = Field(..., max_length=100)
    address: str = Field(..., max_length=255)
    total_spaces: Union[int, float] = Field(...)
    hourly_rate: Any = Field(...)
    operating_hours: Optional[str]=None
    lot_type: Optional[str]=None
    lot_status: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutParkingLotsId(BaseModel):
    id: str = Field(..., max_length=100)
    operator_id: Optional[Union[int, float]]=None
    lot_name: str = Field(..., max_length=100)
    address: str = Field(..., max_length=255)
    total_spaces: Union[int, float] = Field(...)
    hourly_rate: Any = Field(...)
    operating_hours: Optional[str]=None
    lot_type: Optional[str]=None
    lot_status: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostReservations(BaseModel):
    driver_id: Optional[Union[int, float]]=None
    space_id: Optional[Union[int, float]]=None
    start_time_dt: str = Field(..., max_length=100)
    end_time_dt: str = Field(..., max_length=100)
    total_fee: Optional[Any]=None
    payment_status: Optional[str]=None
    ticket_code: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutReservationsId(BaseModel):
    id: str = Field(..., max_length=100)
    driver_id: Optional[Union[int, float]]=None
    space_id: Optional[Union[int, float]]=None
    start_time_dt: str = Field(..., max_length=100)
    end_time_dt: str = Field(..., max_length=100)
    total_fee: Optional[Any]=None
    payment_status: Optional[str]=None
    ticket_code: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetUserProfilesIdQueryParams(BaseModel):
    """Query parameter validation for get_user_profiles_id"""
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


class DeleteUserProfilesIdQueryParams(BaseModel):
    """Query parameter validation for delete_user_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetParkingSpacesIdQueryParams(BaseModel):
    """Query parameter validation for get_parking_spaces_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetParkingLotsIdQueryParams(BaseModel):
    """Query parameter validation for get_parking_lots_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetReservationsIdQueryParams(BaseModel):
    """Query parameter validation for get_reservations_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteParkingSpacesIdQueryParams(BaseModel):
    """Query parameter validation for delete_parking_spaces_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteParkingLotsIdQueryParams(BaseModel):
    """Query parameter validation for delete_parking_lots_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteReservationsIdQueryParams(BaseModel):
    """Query parameter validation for delete_reservations_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
