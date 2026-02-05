from db import engine, Base
from models import Documents

def create_tables():
    # This creates all tables defined in models.py
    Base.metadata.create_all(bind=engine)
    print("Tables created successfully!")

if __name__ == "__main__":
    create_tables()