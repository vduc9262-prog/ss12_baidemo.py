from sqlalchemy.orm import Session
from model import ClassroomModel
from schemas import CreateClassroom


def get_all_classes_service(db: Session):
    return db.query(ClassroomModel).all()


def get_class_by_id_service(db: Session, id: int):
    return db.query(ClassroomModel).filter(ClassroomModel.id == id).first()


def create_class_service(db: Session, new_class: CreateClassroom):
    db_class = ClassroomModel(**new_class.model_dump())

    db.add(db_class)
    db.commit()
    db.refresh(db_class)
    return db_class


def update_class_service(db: Session,id: int,update_class: CreateClassroom):
    db_class = db.query(ClassroomModel).filter(ClassroomModel.id == id).first()

    if db_class is None:
        return None

    for key, value in update_class.model_dump().items():
        setattr(db_class, key, value)

    db.commit()
    db.refresh(db_class)
    return db_class


def delete_class_service(db: Session, id: int):
    db_class = db.query(ClassroomModel).filter(ClassroomModel.id == id).first()

    if db_class is None:
        return None
    db.delete(db_class)
    db.commit()
    return db_class