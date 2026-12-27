import uuid

import requests
import streamlit as st

st.set_page_config(page_title="Your Personal Assistant", page_icon="🪷")
st.title("Your Personal Assistant")

# Off-white and maroon colors
st.markdown(
    """
    <style>
    .stApp, header[data-testid="stHeader"], [data-testid="stBottom"] > div {
        background-color: #FAF7F0;
    }
    .stApp h1 { color: #800000; }
    .stApp p, .stApp li, .stApp label { color: #3D0C0C; }
    [data-testid="stChatMessage"] { background-color: #F1EADF; }
    [data-testid="stChatInput"] div, [data-testid="stTextInput"] div[data-baseweb] {
        background-color: #FFFFFF;
    }
    [data-testid="stChatInput"] > div, [data-testid="stTextInput"] div[data-baseweb="input"] {
        border: 1px solid #800000;
    }
    .stApp textarea, .stApp input {
        color: #3D0C0C !important;
        -webkit-text-fill-color: #3D0C0C;
        caret-color: #800000;
    }
    .stApp textarea::placeholder { color: #8A6A6A; -webkit-text-fill-color: #8A6A6A; }
    [data-testid="stTextInput"] div,
    [data-testid="stTextInput"] input,
    [data-testid="stTextInput"] button {
        background-color: #FFFFFF !important;
    }
    [data-testid="stTextInput"] input {
        color: #3D0C0C !important;
        -webkit-text-fill-color: #3D0C0C !important;
    }
    [data-testid="stTextInput"] button svg { fill: #800000; }
    </style>
    """,
    unsafe_allow_html=True,
)

# Password gate: the assistant can read your mail, so never leave it open
if not st.session_state.get("logged_in"):
    password = st.text_input("Password", type="password")
    if password:
        if password == st.secrets["APP_PASSWORD"]:
            st.session_state.logged_in = True
            st.rerun()
        else:
            st.error("Wrong password. Try again.")
    st.stop()

st.session_state.setdefault("session_id", str(uuid.uuid4()))
st.session_state.setdefault("messages", [])

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])


def ask_agent(text):
    try:
        res = requests.post(
            st.secrets["N8N_WEBHOOK_URL"],
            json={"message": text, "sessionId": st.session_state.session_id},
            headers={"X-API-KEY": st.secrets["N8N_API_KEY"]},
            timeout=180,
        )
        if not res.ok:
            return f"Error {res.status_code}: {res.text[:300]}"
        data = res.json()
        if isinstance(data, list):
            data = data[0]
        return data.get("output", str(data))
    except requests.Timeout:
        return "The reply took too long. Check n8n executions before sending again."
    except (requests.RequestException, ValueError, IndexError) as e:
        return f"Could not get a reply from n8n: {type(e).__name__}. Check that n8n and the tunnel are running."


if prompt := st.chat_input("Ask about tasks, meetings, emails, notes or expenses"):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)
    with st.chat_message("assistant"):
        with st.spinner("Working on it..."):
            reply = ask_agent(prompt)
        st.markdown(reply)
    st.session_state.messages.append({"role": "assistant", "content": reply})