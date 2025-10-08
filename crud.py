# crud.py
from database import db
from models import LeaveRequest, LeaveInDB
from bson import ObjectId
from datetime import datetime

# Create a leave request
async def create_leave(leave: LeaveRequest):
    leave_doc = leave.dict()
    leave_doc["status"] = "Pending"
    leave_doc["created_at"] = datetime.utcnow()
    result = await db["leaves"].insert_one(leave_doc)
    return str(result.inserted_id)

# Get all leave requests
async def get_all_leaves(limit: int = 100):
    cursor = db["leaves"].find().limit(limit)
    return [LeaveInDB(**doc) async for doc in cursor]

# Get a leave by ID
async def get_leave(leave_id: str):
    doc = await db["leaves"].find_one({"_id": ObjectId(leave_id)})
    return LeaveInDB(**doc) if doc else None

# Update a leave (e.g., approve/reject)
async def update_leave(leave_id: str, update_data: dict):
    result = await db["leaves"].update_one(
        {"_id": ObjectId(leave_id)},
        {"$set": update_data}
    )
    if result.modified_count:
        return await get_leave(leave_id)
    return None

# Delete a leave
async def delete_leave(leave_id: str):
    result = await db["leaves"].delete_one({"_id": ObjectId(leave_id)})
    return result.deleted_count
