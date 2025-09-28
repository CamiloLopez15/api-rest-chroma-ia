from fastapi import FastAPI
from pydantic import BaseModel
from typing import Text, Optional
from datetime import datetime
from uuid import uuid4 as uuid

app = FastAPI()


class Post(BaseModel):
    """Post model"""

    id: Optional[str] = None
    title: str
    author: str
    content: Text
    created_at: datetime = datetime.now()
    published_at: Optional[datetime] = None
    published: bool = False

posts: list[Post] = []

@app.get("/")
def read_root():
    return {"Hello": "World"}


@app.get("/posts")
def get_posts():
    return posts


@app.post("/posts")
def create_post(post: Post):
    post.id = str(uuid())
    posts.append(post.dict())
    return post[-1]

@app.get("/posts/{post_id}")
def get_post(post_id: str):
    return next((post for post in posts if post["id"] == post_id), None)
