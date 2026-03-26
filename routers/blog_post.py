from typing import List, Optional

from fastapi import APIRouter, Body, Query
from pydantic import BaseModel

router = APIRouter(
    prefix="/blog", 
    tags=["blog"]
)

class BlogModel(BaseModel):
    title: str
    content: str
    published: Optional[bool] = None

@router.post('/new')
def create_blog(blog: BlogModel , id:int, version: int=1):
    return {
        'id': id,
        'data': blog,
        'version': version
    }

@router.post('/new/{id}/comment')
def create_comment(blog: BlogModel , id:int,
                    comment_id: int=  Query (None, 
                    title='Id of the comment',
                    description='The ID of the comment to create',
                    alias = 'commentId',
                    deprecated=True
                    ),
                    content: str = Body(...,
                         min_length=10,
                         max_length=50,
                         pattern='^[a-z\\s]*$'
                         ),
                         v : Optional[List[str]] = Query(None)
         ):
    return {
        'blog': id,
         'id': id,
        'comment_id': comment_id,
        'content': content ,
        'version': v
    }