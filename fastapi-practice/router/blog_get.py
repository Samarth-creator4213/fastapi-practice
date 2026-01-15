from fastapi import APIRouter
from typing import Optional
from fastapi import FastAPI, status, Response , Depends
from enum import Enum
from router.blog_post import required_functionality

router = APIRouter(prefix='/blog' , tags=['blog'])

@router.get('/all')
def get_all_blogs(page =1 , page_size =10, req_parameter: dict =Depends(required_functionality)):
    return {'message' : f'All {page} blogs on page {page_size}', 'req' : req_parameter}

@router.get('/{id}/comments/{comment_id}')
def get_comment(id: int, comment_id: int , valid: bool = True , username: Optional[str] =None):
    return {'message' : f'blog_id {id} , comment_id {comment_id} , valid {valid} , username {username}'}


class BlogType(str , Enum):
    short= 'short'
    story= 'story'
    howto= 'howto'

@router.get('/type/{type}')
def get_blog_type(type: BlogType):
    return {'message': f'Blog Type {type.value}'}
    
@router.get('/{id}' , status_code= status.HTTP_200_OK)
def get_blog(id: int, response: Response, req_parameter: dict =Depends(required_functionality)):
    if id > 5:
        response.status_code = status.HTTP_404_NOT_FOUND
        return {'error' : f'Blog {id} not found'}
    else: 
        response.status_code = status.HTTP_200_OK
        return {'message' : f'Blog with id {id}', 'req' : req_parameter}


