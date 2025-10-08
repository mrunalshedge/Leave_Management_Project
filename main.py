# main.py
from fastapi import FastAPI
from routers import leave_router

app = FastAPI(title="Leave Management API")

app.include_router(leave_router.router)
