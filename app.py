import streamlit as st
from pathlib import Path

from rag import answer_question
from vector_store import load_index
from storage import load_chunks


INDEX_PATH = "vector_store/faiss.index"
CHUNKS_PATH = "vector_store/chunks.pkl"


st.set_page_config(
    page_title="Campus RAG-Bot",
    page_icon="🎓",
    layout="centered"
)


@st.cache_resource
def load_knowledge_base():
    index = load_index(INDEX_PATH)
    chunks = load_chunks(CHUNKS_PATH)
    return index, chunks


st.title("Campus RAG-Bot")
st.caption("Ask questions about PU CSE syllabus in 2024 Batch.")

if not Path(INDEX_PATH).exists() or not Path(CHUNKS_PATH).exists():
    st.error("Knowledge base not found. Run python rag.py first to build it.")
    st.stop()

try:
    index, chunks = load_knowledge_base()
except Exception as error:
    st.error(f"Could not load the knowledge base: {error}")
    st.stop()


if "messages" not in st.session_state:
    st.session_state.messages = []


with st.sidebar:
    st.header("About")
    st.write("Your answers are generated using the university syllabus.")
    st.write("Powered by FAISS, Sentence Transformers and Llama 3.2.")

    if st.button("Clear chat"):
        st.session_state.messages = []
        st.rerun()


# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])


# Accept a new question
question = st.chat_input("Ask anything about your syllabus...")

if question:
    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        with st.spinner("Searching your syllabus and generating an answer..."):
            try:
                answer = answer_question(question, index, chunks)
            except Exception as error:
                answer = f"Sorry, something went wrong: {error}"

        st.markdown(answer)

    st.session_state.messages.append({
        "role": "assistant",
        "content": answer
    })
