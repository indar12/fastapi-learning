import os
import psycopg2
from psycopg2.extras import RealDictCursor
import time
from typing import Optional, List
from fastapi import Body, Depends, FastAPI, Response, status, HTTPException
from random import randrange
from sqlalchemy.orm import Session
from dotenv import load_dotenv

from . import models, schemas, utils
from .database import engine, get_db, DATABASE_HOST, DATABASE_PORT, DATABASE_NAME, DATABASE_USER, DATABASE_PASSWORD
from .routers import post, user, auth
from fastapi.middleware.cors import CORSMiddleware

load_dotenv()

models.Base.metadata.create_all(bind=engine)  # type: ignore

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

while True:
    try:
        conn = psycopg2.connect(
            host=DATABASE_HOST, 
            port=DATABASE_PORT, 
            database=DATABASE_NAME, 
            user=DATABASE_USER, 
            password=DATABASE_PASSWORD, 
            cursor_factory=RealDictCursor
        )
        cursor = conn.cursor()
        print("Database connection was successful!")
        break
    except Exception as error:
        print("Database connection failed!")
        print("Error:", error)
        time.sleep(2)

my_posts = [{"id": 1, "title": "title of post 1", "content": "content of post 1", "published": True, "rating": 5},
            {"id": 2, "title": "title of post 2", "content": "content of post 2", "published": False}]

def find_post(id):
    for p in my_posts:
        if p["id"] == id:
            return p
        

def find_index_post(id):
    for i, p in enumerate(my_posts):
        if p["id"] == id:
            return i
    
app.include_router(post.router)
app.include_router(user.router)
app.include_router(auth.router)

@app.get("/")
async def root():
    return {"message": "Hello pakki"}

