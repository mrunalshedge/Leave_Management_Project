from fastapi import APIRouter, HTTPException, Query
from models import LeaveRequest
import crud
from datetime import datetime

router = APIRouter(prefix="/leaves", tags=["Leaves"])

@router.post("/", status_code=201)
async def add_leave(leave: LeaveRequest):
    if leave.start_date > leave.end_date:
        raise HTTPException(status_code=400, detail="start_date must be <= end_date")
    leave_id = await crud.create_leave(leave)
    return {"message": "Leave request submitted", "id": leave_id}

@router.get("/")
async def list_leaves(limit: int = Query(100, le=100)):

    return await crud.get_all_leaves(limit=limit)

@router.get("/{leave_id}")
async def read_leave(leave_id: str):
    doc = await crud.get_leave(leave_id)
    if not doc:
        raise HTTPException(status_code=404, detail="Leave not found")
    return doc

@router.put("/{leave_id}")
async def update_leave_status(leave_id: str, status: str):
    if status not in ["Pending", "Approved", "Rejected"]:
        raise HTTPException(status_code=400, detail="Invalid status")
    updated = await crud.update_leave(
        leave_id,
        {"status": status, "processed_at": datetime.utcnow()}
    )
    if not updated:
        raise HTTPException(status_code=404, detail="Leave not found")
    return updated

@router.delete("/{leave_id}")
async def delete_leave(leave_id: str):
    deleted = await crud.delete_leave(leave_id)
    if deleted == 0:
        raise HTTPException(status_code=404, detail="Leave not found")
    return {"message": "Leave deleted"}
