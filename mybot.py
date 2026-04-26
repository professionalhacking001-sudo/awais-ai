import streamlit as st
from groq import Groq

# 1. Page Config
st.set_page_config(page_title="Awais AI", page_icon="✨", layout="centered")

# 2. Premium Gemini Style CSS
st.markdown("""
    <style>
    /* Gradient Background */
    .stApp {
        background: linear-gradient(to bottom, #0f0c29, #302b63, #24243e);
    }
    
    /* User Message (Right Side + Purple/Blue Gradient) */
    div[data-testid="stChatMessage"]:has(span[aria-label="user"]) {
        flex-direction: row-reverse !important;
        background: linear-gradient(135deg, #6a11cb 0%, #2575fc 100%) !important;
        color: white !important;
        border-radius: 20px 20px 0px 20px !important;
        margin-left: auto !important;
        width: fit-content !important;
        padding: 12px !important;
        box-shadow: 0 4px 15px rgba(0,0,0,0.3) !important;
    }

    /* Bot Message (Left Side + Dark Glass Look) */
    div[data-testid="stChatMessage"]:has(span[aria-label="assistant"]) {
        background-color: rgba(255, 255, 255, 0.1) !important;
        backdrop-filter: blur(10px);
        color: white !important;
        border-radius: 20px 20px 20px 0px !important;
        margin-right: auto !important;
        width: fit-content !important;
        padding: 12px !important;
        border: 1px solid rgba(255,255,255,0.1);
    }

    /* Text alignment and font */
    div[data-testid="stChatMessageContent"] {
        text-align: left !important;
        font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    }

    /* Customizing the Input Bar */
    .stChatInput {
        border-radius: 30px !important;
        border: 1px solid #6a11cb !important;
    }
    </style>
    """, unsafe_allow_html=True)

# 3. Sidebar
with st.sidebar:
    st.title("✨ Awais AI")
    st.markdown("---")
    if st.button("➕ Start New Chat", use_container_width=True):
        st.session_state.messages = []
        st.rerun()
    st.info("Tumhara apna AI assistant ab naye colors mein!")

# Header
st.title("✨ Awais AI")
st.caption("Right side par aapka sawal, Left par mera jawab")

# Groq Setup
client = Groq(api_key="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")

if "messages" not in st.session_state:
    st.session_state.messages = []

# 4. Display Chat
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# 5. Chat Input
if prompt := st.chat_input("Mujh se kuch bhi poochein..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        completion = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {"role": "system", "content": "Tera naam Awais AI hai. Roman Urdu mein jawab do. Friendly aur smart bano."},
                {"role": "user", "content": prompt}
            ]
        )
        response = completion.choices[0].message.content
        st.markdown(response)
    
    st.session_state.messages.append({"role": "assistant", "content": response})