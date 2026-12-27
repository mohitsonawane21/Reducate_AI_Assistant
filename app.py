
import sys
import time
from pathlib import Path

import streamlit as st

PROJECT_DIR = Path(__file__).parent
SRC_DIR = PROJECT_DIR / "src"

sys.path.insert(0, str(SRC_DIR))

from assistant import OfflineAIAssistant


st.set_page_config(
    page_title="Reducate AI Assistant",
    page_icon="🤖",
    layout="wide"
)


@st.cache_resource
def load_assistant():
    return OfflineAIAssistant()


st.markdown("""
<style>
.main-title {
    font-size: 2.3rem;
    font-weight: 700;
    text-align: center;
    margin-bottom: 5px;
}
.subtitle {
    text-align: center;
    color: gray;
    margin-bottom: 25px;
}
.source-card {
    background-color: rgba(128,128,128,0.10);
    padding: 12px;
    border-radius: 10px;
    margin-bottom: 10px;
}
</style>
""", unsafe_allow_html=True)


st.markdown(
    '<div class="main-title">🤖 Reducate AI Assistant</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Private, offline document question-answering system</div>',
    unsafe_allow_html=True
)


with st.sidebar:
    st.title("About")
    st.write("AI-powered question answering over a local PDF.")
    st.divider()

    st.subheader("System Information")
    st.write("**Language model:** Qwen 2.5 (1.5B)")
    st.write("**Embedding model:** BGE-base-en-v1.5")
    st.write("**Vector database:** FAISS")
    st.write("**Document:** Stanford AI Index Report 2025")

    st.divider()
    st.caption("Designed for local, privacy-conscious AI assistance.")


try:
    with st.spinner("Loading local AI models..."):
        assistant = load_assistant()

    st.success("Local AI assistant is ready.")

except Exception as error:
    st.error(f"Could not load the AI assistant: {error}")
    st.stop()


if "messages" not in st.session_state:
    st.session_state.messages = []


for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

        if message.get("sources"):
            with st.expander("View retrieved PDF sources"):
                for source in message["sources"]:
                    st.markdown(
                        f"**PDF Page {source['page']}** "
                        f"— Similarity: {source['score']:.4f}"
                    )
                    st.write(source["text"][:500])


question = st.chat_input("Ask a question about the AI Index Report...")


if question:
    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        with st.spinner("Searching document and generating answer..."):
            start_time = time.perf_counter()

            try:
                answer, sources = assistant.ask(question)
                elapsed = time.perf_counter() - start_time

                st.markdown(answer)
                st.caption(f"Response time: {elapsed:.2f} seconds")

                with st.expander("View retrieved PDF sources"):
                    for source in sources:
                        st.markdown(
                            f"**PDF Page {source['page']}** "
                            f"— Similarity: {source['score']:.4f}"
                        )
                        st.write(source["text"][:500])

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer,
                    "sources": sources
                })

            except Exception as error:
                st.error(f"An error occurred: {error}")
