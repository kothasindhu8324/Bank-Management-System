from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routers.auth import router as auth_router
from database import engine, Base
from routers.auth import router as auth_router
from routers.accounts import router as accounts_router
from routers.transactions import router as transactions_router
import models

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Bank Management System",
    description="Banking application using FastAPI and PostgreSQL",
    version="1.0.0"
)
app.include_router(auth_router)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Connect authentication router
app.include_router(auth_router)

# Connect accounts router
app.include_router(accounts_router)
@app.get("/")
def home():
    return {
        "message": "Welcome to Bank Management System"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy"
    }
app.include_router(transactions_router)