from typing import Optional, List, Dict
from fastapi import APIRouter, Query , Body, Path
from pydantic import BaseModel
router = APIRouter(prefix='/blog', tags=['blog'])


class Image(BaseModel):
    url : str
    alias : str

class BlogModel(BaseModel):
    title: str
    content: str
    nb_comment: int
    published: Optional[bool]
    tags: list[str] = []
    metadata: Dict[str,str] = {'key1' : 'val1'}
    Image: Optional[Image] =None

@router.post('/new/{id}')
def create_blog(blog : BlogModel , id: int , version: int = 1):
    return {
        'id': id,
        'data' : blog,
        'version' : version
    }

@router.post('new/{id}/comment/{comment_id}')
def create_comment(blog : BlogModel , id : int , 
     comment_title: int = Query(None,
         title= 'Id of the comment',
         description='Some description for comment_title', 
         alias='commentTitle'),
     content : str  = Body(... ,
            min_length=10,
            max_length=50),
       v:Optional[List[str]]     = Query(None),
       comment_id : int = Path(..., gt=5 , le=10)
       ):
    return {
        'blog' : blog,
        'id' : id,
        'comment_title' : comment_title,
        'content' : content,
        'version' : v,
        'comment_id': comment_id,
    }

def required_functionality():
    return {'message' : 'Learning FastAPI is important'}