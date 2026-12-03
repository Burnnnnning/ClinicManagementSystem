from sqlalchemy.orm import Session

from app.models import db


class MyDatabase:
    @classmethod
    def get_session(cls):
        return Session(db.engine)
