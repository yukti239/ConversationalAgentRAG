from embeddings import create_embedding
from memory import store_message, retrieve_memory

# Store a message
message = "My favorite programming language is Python"

embedding = create_embedding(message)

store_message(message, embedding)

print("Message Stored Successfully!")

# Search for a similar message
query = "Which programming language do I like?"

query_embedding = create_embedding(query)

results = retrieve_memory(query_embedding)

print("\nRetrieved Memory:")
print(results)