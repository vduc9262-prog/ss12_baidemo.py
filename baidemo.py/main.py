from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from sqlalchemy import text
from pydantic import BaseModel
from database import get_db

from classroom_services import (
    get_all_classes_service,
    create_class_service,
    update_class_service,
    delete_class_service
)

app = FastAPI()


class CreateClassroom(BaseModel):
    id: int


class UpdateClassroom(BaseModel):
    id: int


@app.get("/test-connection")
def test_connect(db: Session = Depends(get_db)):
    try:
        db.execute(text("select 1"))
        return {"message": "thành công"}
    except:
        return {"message": "thất bại"}


@app.get("/classrooms")
def get_all_classes(db: Session = Depends(get_db)):
    list_classes = get_all_classes_service(db)

    return {
        "message": "thành công!",
        "data": list_classes
    }


@app.post("/classrooms")
def create_class(new_class: CreateClassroom, db: Session = Depends(get_db)):
    classroom = create_class_service(db, new_class)

    return {
        "message": "Success!",
        "data": classroom
    }


@app.put("/classrooms/{id}")
def update_class(
    id: int,
    classroom_update: UpdateClassroom,
    db: Session = Depends(get_db)
):
    classroom = update_class_service(db, id, classroom_update)

    return {
        "message": "Success!",
        "data": classroom
    }


@app.delete("/classrooms/{id}")
def delete_class(id: int, db: Session = Depends(get_db)):
    classroom = delete_class_service(db, id)

    return {
        "message": "Success!",
        "data": classroom
    }