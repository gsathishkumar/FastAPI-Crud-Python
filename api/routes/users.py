from fastapi import APIRouter, Depends, status, HTTPException
from db.dependencies import get_db_session
from schemas.user import UserCreate, UserUpdate
from models.user import User
from sqlalchemy import select
from sqlalchemy.orm.exc import NoResultFound
from sqlalchemy.ext.asyncio import AsyncSession

router = APIRouter(prefix="/users", tags=["Users"])

@router.get("/", status_code=status.HTTP_200_OK)
async def read_users(session: AsyncSession = Depends(get_db_session)):
    result = await session.execute(select(User))
    users = result.scalars().all()
    return users

@router.post("/", status_code=status.HTTP_201_CREATED)
async def create_user(user: UserCreate, session: AsyncSession = Depends(get_db_session)):
    db_user = User(**user.model_dump())
    session.add(db_user)
    await session.commit()
    await session.refresh(db_user)
    return db_user

@router.get("/{user_id}", status_code=status.HTTP_200_OK)
async def get_user(user_id: int, session: AsyncSession = Depends(get_db_session)):
    # Execute a select query on the User table, filtering by the path parameter
    result = await session.execute(select(User).where(User.user_id == user_id))
    try: 
        user = result.scalars().one()
    except NoResultFound:
    # Handle the case where no user is found
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"User with id: {user_id} not found"
        )
    return user

@router.patch("/", status_code=status.HTTP_200_OK)
async def update_user(user_data: UserUpdate, session: AsyncSession = Depends(get_db_session)):
    # Retrieve existing model
    db_user = await session.get(User, user_data.user_id)
    if not db_user:
        raise HTTPException(status_code=404, detail="User not found")
    
    # Update fields dynamically
    update_dict = user_data.model_dump(exclude_unset=True) # Only update fields sent in request
    for key, value in update_dict.items():
        setattr(db_user, key, value)
    
    # Save changes
    session.add(db_user)
    await session.commit()
    await session.refresh(db_user)
    
    return db_user

@router.delete("/{user_id}", status_code=status.HTTP_200_OK)
async def delete_user(user_id: int, session: AsyncSession = Depends(get_db_session)):
    db_user = await session.get(User, user_id)
    if not db_user:
        raise HTTPException(status_code=404, detail="User not found")
    
    await session.delete(db_user)
    await session.commit()
    await session.flush()

    return {'message' : 'Deleted Successfully'}