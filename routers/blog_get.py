from fastapi import APIRouter, Response, status

from enum import Enum
from typing import Optional

router = APIRouter(
    prefix="/blog",
    tags=["blog"]
)

#@app.get('/blog/all')
#def get_all_blogs():
 #   return {"blogs": "All blogs are provided here"}

@router.get('/all')
def get_all_blogs(page: int, page_size: int):
    return {"blogs": f"All blogs are provided here. Page: {page}, Page Size: {page_size}"}

@router.get('/{id}/comments/{comment_id}')
def get_comment(id: int, comment_id: int, valid: bool = True, username: Optional[str] = None):
    return {"blog_id": id, "comment_id": comment_id, "valid": valid, "username": username}


class BlogType(str, Enum):
       short = "short"
       story = "story"
       howto = "howto"

@router.get('/type/{type}')
def get_blog_type(type: BlogType):
    return{'message': f"Blog type  {type}"}


@router.get('/{id}', status_code= status.HTTP_200_OK)
def get_blog(id : int, response: Response):
    if id > 5:
        response.status_code = status.HTTP_404_NOT_FOUND
        return {"error" : f'Blog with id {id} not found'}
    else:
        response.status_code = status.HTTP_200_OK
        return {"blog_id": id}
