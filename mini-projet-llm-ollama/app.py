"""Interface Streamlit de l'assistant conversationnel."""
import streamlit as st

import config
from llm import OllamaError, list_models, stream_chat
from utils.history import add_message, build_messages, to_text

st.set_page_config(page_title="Assistant local", page_icon="💬")
st.title("Assistant conversationnel local")

history = st.session_state.setdefault("history", [])

try:
    models = list_models()
except OllamaError as e:
    st.error(str(e))
    st.stop()

if not models:
    st.warning(f"Aucun modèle installé. Exécutez : ollama pull {config.DEFAULT_MODEL}")
    st.stop()

with st.sidebar:
    st.header("Réglages")
    index = models.index(config.DEFAULT_MODEL) if config.DEFAULT_MODEL in models else 0
    model = st.selectbox("Modèle", models, index=index)
    temperature = st.slider("Température", 0.0, 1.5, config.DEFAULT_TEMPERATURE, 0.1)
    system_prompt = st.text_area("Prompt système", config.DEFAULT_SYSTEM_PROMPT, height=140)
    if st.button("Nouvelle conversation", use_container_width=True):
        history.clear()
        st.rerun()

for message in history:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if question := st.chat_input("Posez votre question"):
    add_message(history, "user", question)
    with st.chat_message("user"):
        st.markdown(question)
    with st.chat_message("assistant"):
        try:
            answer = st.write_stream(
                stream_chat(model, build_messages(history, system_prompt), temperature)
            )
            add_message(history, "assistant", answer)
        except OllamaError as e:
            history.pop()  # la question sans réponse n'est pas conservée
            st.error(str(e))

if history:
    st.sidebar.download_button("Exporter en TXT", to_text(history), "conversation.txt",
                               use_container_width=True)
