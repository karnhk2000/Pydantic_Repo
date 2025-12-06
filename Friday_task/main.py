from datetime import date
from pydantic import BaseModel, Field, field_validator
from typing import Optional, List

class Address(BaseModel):
    street: str
    city: str
    pincode: int  

class UserInfo(BaseModel):
    first_name: str = None  
    last_name: str = None
    full_name: str = Field(alias="fullName")  
    email: str
    phone: Optional[str] = None  
    age: int                     
    registered_at: date          
    skills: List[str]            
    address: Address             

    @field_validator("age")
    def validate_age(cls, value):
        if value < 18:
            raise ValueError("User must be at least 18 years old")
        return value

    
    @field_validator("skills")
    def validate_skills(cls, value):
        if not value or len(value) == 0:
            raise ValueError("Must contain at least 1 skill")
        return value


input_data = {
    "first_name": "Sachin",
    "last_name": "Kharat",
    "fullName": "Sachin Kharat",
    "email": "sachin@example.com",
    "age": "22",
    "phone": None,
    "registered_at": "2024-12-01",
    "skills": ["python", "selenium", "fastapi"],
    "address": {
        "street": "Palm Avenue",
        "city": "Mumbai",
        "pincode": "400001"
    }
}

# print(input_data["address"])
user = UserInfo.model_validate(input_data)
print(user.model_dump(by_alias=True))