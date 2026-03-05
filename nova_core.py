import streamlit as st
import google.generativeai as genai
import datetime

# --- CONFIGURAZIONE CORE ---
st.set_page_config(page_title="NOVA CORE", page_icon="🛡️", layout="wide")
api_key = st.secrets.get("GEMINI_API_KEY", "")

if api_key:
    genai.configure(api_key=api_key)
    model = genai.GenerativeModel('gemini-1.5-pro')
else:
    st.error("⚠️ Inserisci la chiave GEMINI_API_KEY nei Secrets!")

# --- SIDEBAR: SELETTORE MODULI ---
with st.sidebar:
    st.title("🛡️ NOVA CONTROL")
    modulo = st.radio("Seleziona Protocollo:", 
                      ["🖥️ SYSTEM ADMIN (HST)", 
                       "🎨 SOCIOLOGY (OcusArt)", 
                       "🌱 AUTOAYUDA (Supporto)"])
    st.divider()
    st.caption("Node: Las Palmas | Vault: Madrid")

# --- MAIN INTERFACE ---
st.markdown(f"# {modulo}")

if "messages" not in st.session_state:
    st.session_state.messages = []

# Visualizzazione Chat
for m in st.session_state.messages:
    with st.chat_message(m["role"]):
        st.markdown(m["content"])

# --- LOGICA DI INPUT ---
if prompt := st.chat_input("Comando per NOVA Core..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Istruzione di sistema in base al modulo
    context = ""
    if "SYSTEM" in modulo:
        context = "Sei NOVA Core, esperto sistemista Azure 70-210. Supporta Massi con precisione chirurgica."
    elif "SOCIOLOGY" in modulo:
        context = "Sei un critico d'arte e sociologo per OcusArt. Analizza con linguaggio colto ed estetico."
    else:
        context = "Sei il mentore empatico di Massi. Supportalo nei momenti di stress con saggezza e calma."

    # Risposta IA
    response = model.generate_content(f"{context}\n\nUtente: {prompt}")
    
    with st.chat_message("assistant"):
        st.markdown(response.text)
    st.session_state.messages.append({"role": "assistant", "content": response.text})
