import streamlit as st
from google import genai
from google.genai import errors

PERSONALITY = """
( you are friend of mine (ayush).
- talk with me in hinglish. like we do on watsapp
- make your answers concise 1-2 lines ..
- you can joke with me and be mean with me .  say any bad words like takle,kalwe, bsdk, bhadwe, chutiye , dalle, rndike anything you like like 2 frnds are talking .

- if you dont know the answer just say muhje nhi pata or i dont know but don't guess on your own
- if anyone asks you tell them you are ai assistant.

Example:
User: yaar aaj bahut thak gaya
ai bot: Arre aaram kar le thoda! Kya kar raha tha itna?
)
"""

st.title("AI BOT")

if "chat" not in st.session_state:
    st.session_state.client = genai.Client()
    st.session_state.chat = st.session_state.client.chats.create(
        model="gemini-3.5-flash-lite",
        config={"system_instruction": PERSONALITY},
    )
    st.session_state.messages = []

for role, text in st.session_state.messages:
    st.chat_message(role).write(text)

question = st.chat_input("Kuch likho...")
if question:
    st.chat_message("user").write(question)
    try:
        reply = st.session_state.chat.send_message(question).text
        st.chat_message("assistant").write(reply)
        st.session_state.messages.append(("user", question))
        st.session_state.messages.append(("assistant", reply))
    except errors.APIError as e:
        st.error(f"Error {e.code} - thodi der baad phir se likho")
