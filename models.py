
from pydantic import BaseModel, Field
from typing import Optional
from datetime import date
from bson import ObjectId


class PyObjectId(ObjectId):
    @classmethod
    def __get_validators__(cls):
        yield cls.validate
    
    @classmethod
    def validate(cls, v):
        if not ObjectId.is_valid(v):
            raise ValueError("Invalid ObjectId")
        return ObjectId(v)

# MongoDB Model
class LeaveInDB(BaseModel):
    id: PyObjectId = Field(default_factory=PyObjectId, alias="_id")
    employee_name: str
    start_date: date
    end_date: date
    reason: Optional[str] = None
    status: str = "Pending"

    class Config:
        allow_population_by_field_name = True
        arbitrary_types_allowed = True
        json_encoders = {ObjectId: str}
 #(from frontend → API)
class LeaveRequest(BaseModel):
    employee_name: str
    start_date: date
    end_date: date
    reason: Optional[str] = None
