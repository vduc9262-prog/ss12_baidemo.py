
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

DB_URl = "mysql+pymysql://root:12345678@localhost:3306/student_db"

engine = create_engine(DB_URl)

LocalSession = sessionmaker(
    autoflush=False,
    bind=engine,
    expire_on_commit=False
)

def get_db():
    db = LocalSession()
    try:
        yield db
    finally:
        db.close()