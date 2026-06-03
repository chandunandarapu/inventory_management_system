from pydantic import BaseModel


class CustomerCreate(BaseModel):
    full_name: str
    email: str
    phone: str


class CustomerResponse(CustomerCreate):
    id: int

    class Config:
        from_attributes = True