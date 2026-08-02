import chromadb
from datetime import datetime

# Create or open a persistent ChromaDB database
client = chromadb.PersistentClient(path="vector_db")

# Create or load the collection
collection = client.get_or_create_collection(
    name="conversation_memory"
)


def store_message(message, embedding):
    """
    Store a conversation and its embedding in ChromaDB.
    """

    unique_id = str(collection.count())

    collection.add(
        ids=[unique_id],
        documents=[message],
        embeddings=[embedding],
        metadatas=[
            {
                "timestamp": str(datetime.now()),
                "type": "conversation"
            }
        ]
    )


def retrieve_memory(query_embedding, n_results=3):
    """
    Retrieve the most relevant previous conversations.
    """

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=n_results
    )

    if results["documents"] and len(results["documents"]) > 0:
        return results["documents"][0]

    return []


def get_memory_count():
    """
    Return the total number of stored conversations.
    """

    return collection.count()


def clear_memory():
    """
    Delete all stored memories and create a fresh collection.
    """

    global collection

    client.delete_collection("conversation_memory")

    collection = client.get_or_create_collection(
        name="conversation_memory"
    )


def get_all_memories():
    """
    Returns all stored conversations.
    """
    results = collection.get()
    return results["documents"]


def search_memories(keyword):
    """
    Search memories using a keyword.
    """
    memories = get_all_memories()

    filtered = []

    for memory in memories:
        if keyword.lower() in memory.lower():
            filtered.append(memory)

    return filtered