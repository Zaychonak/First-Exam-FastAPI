from fastapi import FastAPI, HTTPException, Depends, Query
from database import Base, SessionLocal, engine, get_db
from models import Doctor, Department, Operation
from sqlalchemy.orm import joinedload, outerjoin
from schemas import DepartmentCreate, DepartmentDetail, DoctorCreate, DoctorDetail, OperationCreate, OperationDetail
from sqlalchemy import func, desc

app = FastAPI

@app.post('/department', response_model=DepartmentDetail)
def create_department(departnemt : Department, db : SessionLocal = Depends(get_db)):
    dep = db.query(Department).filter(Department.name == departnemt.name).first()
    if dep:
        raise HTTPException(404, 'Error!!!')
    new_department = Department(**departnemt.model_dump())

    db.add(new_department)
    db.commit()
    db.refresh(new_department)

    return new_department

@app.get('/department')
def get_department(db : SessionLocal = Depends(get_db)):
    depar = db.query(Department).all()
    return depar


@app.get('/department/{id}')
def get_department_by_id(id : int,db : SessionLocal = Depends(get_db)):
    depar = db.query(Department).options(selectiload(Department.doctor_r)).filter(Department.id == id).first()
    if not depar:
        raise HTTPException(404, 'Not found')
    
    return depar

@app.put('/depatment/{id}')
def update_department(id: int, department : Department, db : SessionLocal = Depends(get_db)):
    depar = db.query(Department).options(selectiload(Department.doctor_r)).filter(Department.id == id).first()
    if not depar:
        raise HTTPException(404, 'Not found')
    
    departm = db.query(Department).filter(Department.name == department.name, Department.id != id)
    if departm:
        raise HTTPException(400, 'Error we have this ...')

    db.commit()
    db.refresh(depar)
    return depar


@app.delete('/depatment/{id}')
def delete_departnemt(id : int, db :SessionLocal = Depends(get_db)):
        depar = db.query(Department).filter(Department.id == id).first()
        if not depar:
            raise HTTPException(404, 'Not found')

        db.delete(depar)
        db.commit()


@app.post('/doctors', response_model = list[DoctorDetail])
def create_doctor(doctor : Doctor, db: SessionLocal = Depends(get_db)):
    doc = db.query(Department).filter(Department.id == doctor.department_id).first()
    if not doc:
        raise HTTPException(404, 'Error!!!')
    new_doc = Doctor(**doctor.model_dump())
    db.add(new_doc)
    db.commit()
    db.refresh(new_doc)
    return new_doc

@app.get('/doctors')
def get_doctor(db : SessionLocal = Department(get_db)):
    doc = db.query(Doctor).options(joinedload(Doctor.department)).all()
    return doc


@app.get('/doctors/{id}')
def get_doctor_by_id(id : int, db: SessionLocal = Department(get_db)):
    doc = (db.query(Doctor).options(joinedload(Doctor.department).selectinload(Doctor.operation)).filter(Doctor.id == id).first())

    if not doc:
        raise HTTPException(404, 'Error not found')

    return {
        'doc' : [r.asdict for r in doc]
    }

@app.put('/doctors/{id}')
def update_doctor(id : int, doctor : Doctor, db : SessionLocal = Department(get_db)):
    doc = db.query(Doctor).filter(Doctor.id == id).first()
    if not doc:
        raise HTTPException(404, 'Error')

    docc = db.query(Doctor).filter(Department.id == doctor.department_id).first()
    if not docc:
        raise HTTPException(404, 'Error')

    for key, value in doctor.model_dump().items():
        setattr(doc, key, value)

        db.commit()
        db.refresh(doc)
        return doc

@app.delete('/doctor/{id}')
def delete_doctor(id : int, doctor : Doctor, db : SessionLocal = Department(get_db)):
    doc = db.query(Doctor).filter(Doctor.id == id).first()
    if not doc:
        raise HTTPException(404, 'Error')

    db.delete()
    db.commit()


@app.post('/operation', response_model=OperationDetail)
def create(operation : Operation, db: SessionLocal = Depends(get_db)):
    oper = db.query(Doctor).filter(Doctor.id == operation.doctor_id).first()
    if not oper:
        raise HTTPException(404, 'Error')

    new_oper = Operation(**operation.model_dump())
    db.add(new_oper)
    db.commit()
    db.refresh(new_oper)
    return new_oper

    
@app.get('/operation')
def get_operation()
