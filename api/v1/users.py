from fastapi import APIRouter
from typing import List
from fastapi import HTTPException,status
from domain.users import User,UpdateUser

from app.utils.constants import users_data

router=APIRouter()


@router.get("/",response_model=List[User])
async def get_all_users():
    return users_data

@router.post("/",status_code=status.HTTP_201_CREATED )
async def create_user(user_data:User)->dict:
    # user_data is a a JSON objec so convert it to dict by model_dump() method
    new_user=user_data.model_dump()
    users_data.routerend(new_user)
    return new_user

@router.get("/{user_id}")
async def get_user_by_id(user_id:int)->dict:
    for user in users_data:
        if user["id"]==user_id:
            return user
    
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="User not found")


@router.patch("/{user_id}")
async def update_user(user_id:int, update_data:UpdateUser)->dict:
    for user in users_data:
        if user["id"]==user_id:
            user.update(update_data.model_dump())
            return user
    
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="User not found")
@router.delete("/{user_id}",status_code=status.HTTP_204_NO_CONTENT)
async def delete_user(user_id:int):
    for user in users_data:
        if user['id']==user_id:
            users_data.remove(user)
            return
        
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="User not found")
