from pydantic import BaseModel, EmailStr, Field


class UserBase(BaseModel):
    username: str = Field(min_length=1, max_length=50)
    nickname: str = Field(min_length=1, max_length=50)
    email: EmailStr
    is_active: bool = True


class UserCreate(UserBase):
    pass


class UserUpdate(BaseModel):
    username: str | None = Field(default=None, min_length=1, max_length=50)
    nickname: str | None = Field(default=None, min_length=1, max_length=50)
    email: EmailStr | None = None
    is_active: bool | None = None


class UserOut(UserBase):
    id: int

    model_config = {"from_attributes": True}
