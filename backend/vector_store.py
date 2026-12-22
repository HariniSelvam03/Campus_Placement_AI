
import chromadb

# Create ChromaDB client
client = chromadb.PersistentClient(
    path="chroma_db"
)

# Create collection
collection = client.get_or_create_collection(
    name="placement_documents"
)


# Store PDF chunks with source information
def store_chunks(chunks, source_name):

    if not chunks:
        return "No text chunks found!"

    ids = [
        f"{source_name}_chunk_{i}"
        for i in range(len(chunks))
    ]

    metadatas = [
        {"source": source_name}
        for _ in chunks
    ]

    collection.upsert(
        documents=chunks,
        ids=ids,
        metadatas=metadatas
    )

    return "PDF chunks stored successfully!"


# Search relevant PDF information
def search_chunks(question):

    if collection.count() == 0:
        return []

    results = collection.query(
        query_texts=[question],
        n_results=min(6, collection.count())
    )

    documents = results.get("documents", [[]])
    metadatas = results.get("metadatas") or [[]]

    if not documents or not documents[0]:
        return []

    search_results = []

    for document, metadata in zip(
        documents[0],
        metadatas[0]
    ):

        metadata = metadata or {}

        search_results.append({
            "text": document,
            "source": metadata.get(
                "source",
                "Unknown PDF"
            )
        })

    return search_results
