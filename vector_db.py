import chromadb
from openai import OpenAI
import os
from dotenv import load_dotenv

load_dotenv()

# client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# chroma_client = chromadb.Client()
chroma_client = chromadb.Client(
    settings=chromadb.Settings(
        persist_directory="./chroma_db"
    )
)
collection = chroma_client.get_or_create_collection("reseach_documents")

def create_embeddings(docs):
    texts = [doc['content'] for doc in docs]
    ids = [doc['id'] for doc in docs]

    # response = client.embeddings.create(
    #     models="text-embedding-3-small",
    #     input = texts
    # )
    #
    # embeddings = [ e.embeddings  for e in response.data]

    collection.add(
        documents = texts,
        metadatas=[{"title": doc["title"]} for doc in docs],
        ids = [str(id_) for id_ in ids]
    )

    print(f"Added {len(docs)} documents to Chroma")


    results = collection.get(
        ids=['1', '2'],  # or just omit ids to get all
        include=["embeddings"]  # Use the same IDs you added
    )

    # results contains embeddings if you ask for them
    print(results)

def search(query, n_results=3):
    """
    Returns the top n_results documents from Chroma for a query
    """
    results = collection.query(
        query_texts=[query],
        n_results=n_results
    )

    # Returns list of document contents
    return results["documents"][0]
