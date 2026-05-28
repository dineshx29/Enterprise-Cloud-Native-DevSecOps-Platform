from datetime import datetime, timedelta, timezone
from typing import Annotated
from uuid import uuid4

from fastapi import Depends, FastAPI, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from jose import jwt
from pydantic import BaseModel, EmailStr

app = FastAPI(title="Auth Service", version="0.1.0")

JWT_SECRET = "change-me"
JWT_ALGORITHM = "HS256"
JWT_ISSUER = "enterprise-platform"
JWT_AUDIENCE = "enterprise-platform-users"
ACCESS_TOKEN_MINUTES = 30

users: dict[str, dict[str, str]] = {}


class RegistrationRequest(BaseModel):
    username: str
    password: str
    email: EmailStr


class TokenResponse(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str = "bearer"


class ProfileResponse(BaseModel):
    user_id: str
    username: str
    email: EmailStr
    roles: list[str]


@app.get("/healthz")
def healthz() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/register", response_model=ProfileResponse, status_code=status.HTTP_201_CREATED)
def register(payload: RegistrationRequest) -> ProfileResponse:
    user_id = str(uuid4())
    users[payload.username] = {
        "user_id": user_id,
        "username": payload.username,
        "password": payload.password,
        "email": payload.email,
        "roles": "user,platform-reader",
    }
    return ProfileResponse(
        user_id=user_id,
        username=payload.username,
        email=payload.email,
        roles=["user", "platform-reader"],
    )


@app.post("/login", response_model=TokenResponse)
def login(form_data: Annotated[OAuth2PasswordRequestForm, Depends()]) -> TokenResponse:
    user = users.get(form_data.username)
    if user is None or user["password"] != form_data.password:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")

    now = datetime.now(timezone.utc)
    access_payload = {
        "sub": user["user_id"],
        "username": user["username"],
        "roles": user["roles"].split(","),
        "iss": JWT_ISSUER,
        "aud": JWT_AUDIENCE,
        "iat": int(now.timestamp()),
        "exp": int((now + timedelta(minutes=ACCESS_TOKEN_MINUTES)).timestamp()),
    }
    refresh_payload = {
        "sub": user["user_id"],
        "typ": "refresh",
        "iat": int(now.timestamp()),
        "exp": int((now + timedelta(days=7)).timestamp()),
    }
    return TokenResponse(
        access_token=jwt.encode(access_payload, JWT_SECRET, algorithm=JWT_ALGORITHM),
        refresh_token=jwt.encode(refresh_payload, JWT_SECRET, algorithm=JWT_ALGORITHM),
    )


@app.get("/profile", response_model=ProfileResponse)
def profile(username: str) -> ProfileResponse:
    user = users.get(username)
    if user is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    return ProfileResponse(
        user_id=user["user_id"],
        username=user["username"],
        email=user["email"],
        roles=user["roles"].split(","),
    )


@app.post("/refresh-token", response_model=TokenResponse)
def refresh_token() -> TokenResponse:
    now = datetime.now(timezone.utc)
    payload = {
        "sub": "refresh-session",
        "typ": "access",
        "iat": int(now.timestamp()),
        "exp": int((now + timedelta(minutes=ACCESS_TOKEN_MINUTES)).timestamp()),
    }
    return TokenResponse(
        access_token=jwt.encode(payload, JWT_SECRET, algorithm=JWT_ALGORITHM),
        refresh_token=jwt.encode(payload, JWT_SECRET, algorithm=JWT_ALGORITHM),
    )
