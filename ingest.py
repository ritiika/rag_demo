from db import SessionLocal
from models import Documents

def ingest_sample_data():
    db = SessionLocal()

    docs = [
        Documents(title="Vendor A – Cloud Strategy",
                 content="Vendor A focuses on cost optimization and scalability..."),
        Documents(title="Vendor B – Risk Assessment",
                 content="Key risks include vendor lock-in and compliance issues..."),
    ]
    db.add_all(docs)
    db.commit()
    db.close()

if __name__ == "__main__":
    ingest_sample_data()