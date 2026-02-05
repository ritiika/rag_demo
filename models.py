from sqlalchemy import Integer, String, Column
from db import Base


class Documents(Base):
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    content = Column(String, nullable=False)

    __tablename__="documents"