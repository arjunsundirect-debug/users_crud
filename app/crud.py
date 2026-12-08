from sqlalchemy.orm import Session
from .models import User
from .schemas import UserCreate, UserUpdate


def create_user(db: Session, user: UserCreate):
    db_user = User(
        name=user.name,
        email=user.email,
        age=user.age
    )

    db.add(db_user)
    db.commit()
    db.refresh(db_user)

    return db_user


def get_user(db: Session, user_id: int):
    return db.query(User).filter(
        User.id == user_id
    ).first()


def get_users(db: Session):
    return db.query(User).all()


def update_user(
        db: Session,
        user_id: int,
        user: UserUpdate):

    db_user = db.query(User).filter(
        User.id == user_id
    ).first()

    if not db_user:
        return None

    db_user.name = user.name
    db_user.email = user.email
    db_user.age = user.age

    db.commit()
    db.refresh(db_user)

    return db_user


def delete_user(db: Session, user_id: int):
    db_user = db.query(User).filter(
        User.id == user_id
    ).first()

    if not db_user:
        return None

    db.delete(db_user)
    db.commit()

    return db_user