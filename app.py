from db import SessionLocal
from models import Documents
from vector_db import create_embeddings, search

db = SessionLocal()
docs_in_db = db.query(Documents).all()
db.close()

# Convert to dict format for embeddings
docs_list = [{"id": doc.id, "title": doc.title, "content": doc.content} for doc in docs_in_db]

# Create embeddings and store in Chroma
create_embeddings(docs_list)

# Test a query

# results = search("vendor risks")
# print("Top results:", results)
