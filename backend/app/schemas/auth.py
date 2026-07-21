import uuid

from pydantic import BaseModel, EmailStr, Field, field_validator


class RegisterRequest(BaseModel):
    display_name: str = Field(min_length=1, max_length=255)
    email: EmailStr
    password: str = Field(min_length=12)

    @field_validator("password")
    @classmethod
    def password_not_whitespace_only(cls, v: str) -> str:
        if v.strip() == "":
            raise ValueError("Password cannot be whitespace only")
        return v


class LoginRequest(BaseModel):
    email: EmailStr
    password: str


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"


class UserResponse(BaseModel):
    id: uuid.UUID
    email: str
    display_name: str
    timezone: str
    avatar_url: str | None

    model_config = {"from_attributes": True}
