import os
from sqlalchemy import Column, Integer, String, create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

URL = os.getenv("DATABASE_URL", "mysql+pymysql://root:@localhost:3306/examen_api")
engine = create_engine(URL, pool_pre_ping=True)
Session = sessionmaker(bind=engine)
Base = declarative_base()


class Usuario(Base):
    __tablename__ = "usuarios"
    id = Column(Integer, primary_key=True)
    username = Column(String(50), unique=True)
    password_hash = Column(String(100))


def get_db():
    db = Session()
    try:
        yield db
    finally:
        db.close()
