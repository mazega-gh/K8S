from pydantic import BaseModel, Field

class CarBase(BaseModel):
    brand: str = Field(..., min_length=1)
    model: str = Field(..., min_length=1)
    year: int = Field(..., gt=1885)
    price: float = Field(..., gt=0)
    available: bool = True

class CarCreate(CarBase):
    pass

class CarResponse(CarBase):
    id: int
    class Config:
        from_attributes = True

class UserCreate(BaseModel):
    username: str
    password: str

class UserResponse(BaseModel):
    id: int
    username: str
    class Config:
        from_attributes = True

class Token(BaseModel):
    access_token: str
    token_type: str