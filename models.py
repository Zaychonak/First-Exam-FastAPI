from sqlalchemy import Column, Integer, String, Float, ForeignKey, func, Date
from sqlalchemy.orm import relationship
from database import Base

class Department(Base):
    __tablename__ = 'department'

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100))
    floor = Column(Integer)
    budget = Column(Float)
    doctor_r = relationship('Doctor', back_populates='department_id')


class Doctor(Base):
    __tablename__ = 'doctor'

    id = Column(Integer, primary_key=True, index=True)
    full_name = Column(String(100))
    specialization = Column(String(100))
    salary = Column(Float)
    department_id = Column(Integer, ForeignKey('department.id'))
    department = relationship('Department', back_populates='doctor_r')
    operation = relationship('Operation', back_populates='doctor_operation')


class Operation(Base):
    __tablename__ = 'operation'
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100))
    operation_date = Column(Date)
    cost = Column(Float)
    doctor_id = Column(Integer, ForeignKey('doctor.id'))
    doctor_operation = relationship('Doctor', back_populates='operation')
