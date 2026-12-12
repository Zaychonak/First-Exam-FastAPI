from pydantic import BaseModel, Field, field_validator
from models import Doctor, Department, Operation
from datetime import date

class DepartmentCreate(BaseModel):
    name : str = Field(min_length=3, max_length=100)
    floor : int = Field(gt=0)
    budget : int = Field(gt=0)


class DoctorCreate(BaseModel):
    full_name : str
    specialization : str
    salary: float
    department_id : int

    @field_validator('full_name'
    @classmethod)
    def validate_full_name(cls, self):
        name = name.strip()
        if not name:
            raise ValueError('Error enter your fullname!!!')
        return name
    

class OperationCreate(BaseModel):
    name: str = Field(min_leght = 2, max_length = 100)
    operation_date : date
    cost : float = Field(gt=0)
    doctor_id = int


class DepartmentDetail(BaseModel):
    name : str = Field(min_length=3, max_length=100)
    floor : int = Field(gt=0)
    budget : int = Field(gt=0)

class DoctorDetail(BaseModel):
    full_name : str
    specialization : str
    salary: float
    department_id : list[DepartmentCreate]

    class Config:
        from_attributes = True

class OperationDetail(BaseModel):
    name: str
    operation_date : date
    cost : int = Field(gt=0)
    doctor_id = list[DoctorCreate]

    class Config:
        from_attributes = True


