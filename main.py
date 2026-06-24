from fastapi.responses import JSONResponse
import os
from dotenv import load_dotenv


from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy import create_engine, Column, Integer, String,Float
from sqlalchemy.orm import sessionmaker, Session, declarative_base
from pydantic import BaseModel, EmailStr, Field

from db_connection import Base,engine,get_db

app = FastAPI(title="Student API")
@app.get("/")
def home():
    return {"message": "Student API Running Successfully"}



#SQLALchemy Model
class Student(Base):
    __tablename__ = "students_detail"
    
    id = Column(Integer,primary_key=True,index=True)
    first_name= Column(String,nullable=False)
    last_name=Column(String,nullable=False)
    age =Column(Integer,nullable=False)
    grade = Column(Float,default=0.0)
    email = Column(String,unique=True,index=True,nullable=True)
    
#Create all tables (for simplicity:use alembic in Production)
Base.metadata.create_all(bind=engine)

#Pydantic Scheme 

from pydantic import BaseModel, EmailStr, Field, ConfigDict


class StudentCreate(BaseModel):
    first_name: str
    last_name: str
    age: int = Field(ge=5, le=25)
    grade: float = Field(ge=0.0, le=10.0)
    email: EmailStr


class StudentOut(BaseModel):
    id: int
    first_name: str
    last_name: str
    age: int
    grade: float
    email: EmailStr

    model_config = ConfigDict(from_attributes=True)




#Create a student 
@app.post("/students/", response_model=StudentOut, status_code=status.HTTP_201_CREATED)
def create_student(student: StudentCreate, db: Session = Depends(get_db)):
# Check if email already exists
    existing = db.query(Student).filter(Student.email == student.email).first()
    if existing:
        return JSONResponse(
            status_code=400,
            content={
                "status": "error",
                "message": "Email already registered"
            }
        )
    db_student = Student(
    first_name=student.first_name,
    last_name=student.last_name,
    age=student.age,
    grade=student.grade,
    email=student.email,
)
    db.add(db_student)
    db.commit()
    db.refresh(db_student)
    return db_student


#get by id
@app.get("/students/{student_id}", response_model=StudentOut)
def get_student(student_id: int, db: Session = Depends (get_db)):
    student = db.query (Student).filter(Student.id == student_id).first()
    if not student:
        return JSONResponse(
            status_code=404,
            content={
                "status": "error",
                "message": "Student not found"
            }
    )
    return student

@app.patch("/students/{student_id}", response_model=StudentOut)
def update_grade(student_id: int,new_grade: float,db: Session = Depends(get_db)):
    student = db.query(Student).filter(Student.id == student_id).first()
    if not student:
        return JSONResponse(
            status_code=404,
            content={
                "status": "error",
                "message": "Student not found in db"
            }
        )

    if new_grade < 0 or new_grade > 10:
        return JSONResponse(
            status_code=400,
            content={
                "status": "error",
                "message": "Incorrect grade"
            }
        )
    
    # Update grade
    student.grade = new_grade

    # Save changes
    db.commit()

    # Refresh updated object
    db.refresh(student)

    return student

@app.delete("/students/{student_id}", response_model=StudentOut)
def delete_data(student_id: int, db: Session = Depends(get_db)):
    
    # Find student
    student = db.query(Student).filter(Student.id == student_id).first()

    # Check if exists
    if not student:
        return JSONResponse(
            status_code=404,
            content={
                "status": "error",
                "message": "Student not found"
            }
        )

    db.delete(student)
    db.commit()

    return student
