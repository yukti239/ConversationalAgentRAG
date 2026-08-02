from embeddings import create_embedding
from memory import store_message, retrieve_memory
from chatbot import ask_gemini


def chat_with_memory(user_message):
    """
    Handles conversation using Retrieval-Augmented Generation (RAG).
    """

    # Step 1: Create embedding for the user's message
    query_embedding = create_embedding(user_message)

    # Step 2: Retrieve similar memories from ChromaDB
    memories = retrieve_memory(query_embedding)

    # Step 3: Convert retrieved memories into context
    if memories:
        context = "\n".join(memories)
    else:
        context = "No previous conversation found."

    # Step 4: Build prompt for Gemini
    prompt = f"""
You are an intelligent conversational assistant.

You have access to previous conversations stored in memory.

Use the retrieved memory only if it is relevant to the current question.

Do not make up information that is not present in memory.

-------------------------
Retrieved Memory:
{context}

-------------------------
Current User Question:
{user_message}

Provide a clear, helpful and natural response.
"""

    # Step 5: Generate response using Gemini
    response = ask_gemini(prompt)

    # Step 6: Store the complete conversation in memory
    conversation = f"""
User: {user_message}

Assistant: {response}
"""

    conversation_embedding = create_embedding(conversation)

    store_message(conversation, conversation_embedding)

    # Step 7: Return the response
    return response