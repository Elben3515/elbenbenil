from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session

from database import Base
from database import engine
from database import SessionLocal

from models import User
from schemas import Register
from schemas import Login

from auth import (
    hash_password,
    verify_password,
    create_token
)

app = FastAPI()

Base.metadata.create_all(bind=engine)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.post("/register")
def register(
        user: Register,
        db: Session = Depends(get_db)
):

    check = db.query(User).filter(
        User.email == user.email
    ).first()

    if check:
        raise HTTPException(
            status_code=400,
            detail="Email already exists"
        )

    new_user = User(
        username=user.username,
        email=user.email,
        password=hash_password(
            user.password
        )
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return {
        "message": "Registration Successful"
    }


@app.post("/login")
def login(
        user: Login,
        db: Session = Depends(get_db)
):

    db_user = db.query(User).filter(
        User.email == user.email
    ).first()

    if not db_user:
        raise HTTPException(
            status_code=401,
            detail="Invalid Email"
        )

    if not verify_password(
            user.password,
            db_user.password
    ):
        raise HTTPException(
            status_code=401,
            detail="Invalid Password"
        )

    token = create_token(
        {
            "id": db_user.id,
            "username": db_user.username,
            "email": db_user.email
        }
    )

    return {
        "access_token": token,
        "token_type": "bearer"
    }