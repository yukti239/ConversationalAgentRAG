import streamlit as st
from rag import chat_with_memory
from chatbot import summarize_conversation
from memory import (
    clear_memory,
    get_memory_count,
    get_all_memories,
    search_memories
)

st.set_page_config(
    page_title="Conversational Agent with Long-Term Memory",
    page_icon="🤖",
    layout="wide"
)

# ---------------- Sidebar ---------------- #

st.sidebar.title("🤖 Conversational Agent")

st.sidebar.write("### Project Details")
st.sidebar.write("📌 Long-Term Memory using RAG")
st.sidebar.write("🧠 Embedding Model: all-MiniLM-L6-v2")
st.sidebar.write("🗄️ Vector Database: ChromaDB")
st.sidebar.write("🤖 LLM: Gemini 3.5 Flash")

st.sidebar.markdown("---")

# Memory Counter
memory_count = get_memory_count()
st.sidebar.metric("📚 Stored Memories", memory_count)

# ---------------- Search Memory ---------------- #

st.sidebar.markdown("---")
st.sidebar.subheader("🔍 Search Memory")

keyword = st.sidebar.text_input("Enter keyword")

if keyword:

    results = search_memories(keyword)

    if results:

        st.sidebar.success(f"{len(results)} memory(s) found")

        for i, memory in enumerate(results, start=1):

            with st.sidebar.expander(f"Result {i}"):

                st.write(memory)

    else:

        st.sidebar.warning("No matching memory found.")

# ---------------- View Stored Memories ---------------- #

st.sidebar.markdown("---")

if st.sidebar.checkbox("📂 View Stored Memories"):

    memories = get_all_memories()

    if len(memories) == 0:

        st.sidebar.info("No memories stored yet.")

    else:

        st.sidebar.subheader("Stored Conversations")

        for i, memory in enumerate(memories, start=1):

            with st.sidebar.expander(f"Memory {i}"):

                st.write(memory)

# ---------------- Conversation Summary ---------------- #

st.sidebar.markdown("---")

if st.sidebar.button("📝 Summarize Conversation"):

    memories = get_all_memories()

    if len(memories) == 0:

        st.sidebar.warning("No conversation available.")

    else:

        conversation = "\n\n".join(memories)

        summary = summarize_conversation(conversation)

        st.sidebar.subheader("📄 Conversation Summary")

        st.sidebar.write(summary)

# ---------------- Export Chat ---------------- #

st.sidebar.markdown("---")

if st.sidebar.button("📥 Export Chat History"):

    if "messages" in st.session_state and len(st.session_state.messages) > 0:

        chat_text = ""

        for message in st.session_state.messages:

            role = message["role"].capitalize()

            chat_text += f"{role}: {message['content']}\n\n"

        with open("conversation_history.txt", "w", encoding="utf-8") as file:

            file.write(chat_text)

        st.sidebar.success("Conversation exported successfully!")

    else:

        st.sidebar.warning("No conversation available.")

# ---------------- Clear Memory ---------------- #

st.sidebar.markdown("---")

if st.sidebar.button("🗑️ Clear Memory"):

    clear_memory()

    st.session_state.messages = []

    st.sidebar.success("Memory Cleared Successfully!")

    st.rerun()

# ---------------- Main Page ---------------- #

st.title("🤖 Conversational Agent with Long-Term Memory using RAG")

st.info(
    "This chatbot remembers previous conversations using "
    "Retrieval-Augmented Generation (RAG)."
)

# Initialize Chat History

if "messages" not in st.session_state:
    st.session_state.messages = []

# Display Chat History

for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])

# Chat Input

prompt = st.chat_input("Type your message here...")

if prompt:

    # Show User Message

    with st.chat_message("user"):

        st.markdown(prompt)

    st.session_state.messages.append(
        {
            "role": "user",
            "content": prompt
        }
    )

    # Generate AI Response

    response = chat_with_memory(prompt)

    with st.chat_message("assistant"):

        st.markdown(response)

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": response
        }
    )