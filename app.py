import streamlit as st
from client import MCPClient
import os
import json

# =========================
# 🤖 MCP CLIENT
# =========================
client = MCPClient()

def agent(pergunta: str):
    return client.run(pergunta)


# =========================
# 🎨 UI CONFIG
# =========================
st.set_page_config(page_title="Agente Climático MCP", layout="centered")

st.title("🌍 Agente Climático MCP")
st.write("Arquitetura: User → LLM Local (Ollama) → MCP → Tools")

st.sidebar.title("⚙️ Sistema")
st.sidebar.info("""
- Modelo: phi3 / tinyllama (quantizado)
- Backend: Ollama
- MCP Server: FastAPI
- Tools: cálculo, arquivos, voz, vídeo
""")

# =========================
# 💬 CHAT STATE
# =========================
if "chat" not in st.session_state:
    st.session_state.chat = []

# =========================
# 🧼 FORMATADOR
# =========================
def formatar_resposta(resp):

    if isinstance(resp, dict):
        if "result" in resp:
            return f"🧠 Resultado:\n{resp['result']}"
        if "status" in resp:
            return f"⚠️ {resp['status']}\n{resp}"
    
    try:
        return json.dumps(resp, indent=2, ensure_ascii=False)
    except:
        return str(resp)

# =========================
# 📩 INPUT
# =========================
user_input = st.chat_input("Pergunte sobre mudanças climáticas...")

if user_input:
    resposta = agent(user_input)

    st.session_state.chat.append(("user", user_input))
    st.session_state.chat.append(("assistant", resposta))

# =========================
# 💬 CHAT RENDER
# =========================
for role, msg in st.session_state.chat:
    with st.chat_message(role):

        if role == "assistant":
            st.markdown(formatar_resposta(msg))
        else:
            st.markdown(msg)

#  python -m streamlit run app.py