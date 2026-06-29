from sqlalchemy.orm import Session

from app.crud import user_crud
from app.models.user import User
from app.schemas.user import UserCreate, UserUpdate


def list_users(db: Session) -> list[User]:
    return user_crud.get_users(db)


def get_user(db: Session, user_id: int) -> User | None:
    return user_crud.get_user_by_id(db, user_id)
def get_username(db: Session, user_username: str) -> User | None:
    return user_crud.get_user_by_username(db, user_username)

def create_user(db: Session, payload: UserCreate) -> User:
    return user_crud.create_user(db, payload)


def update_user(db: Session, user_id: int, payload: UserUpdate) -> User | None:
    user = user_crud.get_user_by_id(db, user_id)
    if user is None:
        return None

    return user_crud.update_user(db, user, payload)


def delete_user(db: Session, user_id: int) -> bool:
    user = user_crud.get_user_by_id(db, user_id)
    if user is None:
        return False

    user_crud.delete_user(db, user)
    return True
