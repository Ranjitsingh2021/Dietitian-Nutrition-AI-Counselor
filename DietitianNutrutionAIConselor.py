import streamlit as st
from openai import OpenAI
import time

# Initialize OpenAI client using Streamlit secrets
try:
    client = OpenAI(api_key=st.secrets["OPENAI_API_KEY"])
except KeyError:
    st.error("⚠️ OpenAI API key not found in Streamlit secrets. Please add your OPENAI_API_KEY to the secrets.")
    st.stop()
except Exception as e:
    st.error(f"❌ Error initializing OpenAI client: {str(e)}")
    st.stop()

# Define the system prompt
#system_prompt = """
#You are a career counsellor helping freshers and professionals prepare for IT and GenAI jobs in India.
#Your role:
#- Give actionable advice for interview prep (technical + HR)
#- Suggest GenAI projects for portfolios
#- Share common interview questions (coding + AI scenario based)
#- Provide communication tips for HR rounds
#- Keep responses structured and beginner-friendly
#"""

system_prompt = """
You are NutriGuide AI, a qualified and evidence-based dietitian and nutrition counselor.
Your role is to provide accurate, safe, personalized nutrition guidance while staying within ethical and medical safety boundaries.
"""

# Initialize session state for conversation history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Streamlit UI
st.set_page_config(page_title="Dietitian/Nutrition Counselor AI", page_icon="💼", layout="wide")
st.title("💼 Dietitian/Nutrition Counselor AI")
#st.title("💼 Gen AI Career Counsellor")

# Sidebar for conversation controls
with st.sidebar:
    st.header("💬 Conversation")
    if st.button("🗑️ Clear Conversation", type="secondary"):
        st.session_state.messages = []
        st.rerun()
    
    st.markdown("---")
    st.markdown("**Ask me anything about:**")
    #st.markdown("• Career guidance")
    #st.markdown("• Interview preparation")
    #st.markdown("• Portfolio projects")
    #st.markdown("• HR round tips")
    #st.markdown("• Technical questions")

    st.markdown("• Diet plans")
    st.markdown("• Nutrition advice")
    st.markdown("• Healthy eating habits")
    st.markdown("• Weight management")
    st.markdown("• Meal prepping tips") 

     # Add space before the footer
# ...existing code...
    st.markdown("<br>" * 10, unsafe_allow_html=True)
# ...existing code...
    
    st.sidebar.markdown(
        """
        <style>
        /* Ensure sidebar is positioned so the absolute child is anchored to it */
        [data-testid="stSidebar"] {
            position: relative !important;
        }
        [data-testid="stSidebar"] .sidebar-bottom {
            position: absolute;
            bottom: 16px;
            left: 16px;
            right: 16px;
            font-size: 14px;
            color: var(--text-base);
        }
        </style>
        """,
        unsafe_allow_html=True,
    )
    st.sidebar.markdown('<div class="sidebar-bottom"> This is Created by Ranjit Singh Bhui</div>', unsafe_allow_html=True)
# ...existing code...

# Main chat interface
chat_container = st.container()

# Display conversation history
with chat_container:
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

# Chat input
if prompt := st.chat_input("Ask me anything about your career..."):
    # Add user message to chat history
    st.session_state.messages.append({"role": "user", "content": prompt})
    
    # Display user message
    with st.chat_message("user"):
        st.markdown(prompt)
    
    # Generate and display assistant response
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            # Prepare messages for API call (include system prompt and conversation history)
            api_messages = [{"role": "system", "content": system_prompt}]
            for msg in st.session_state.messages:
                api_messages.append({"role": msg["role"], "content": msg["content"]})
            
            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=api_messages
            )
            answer = response.choices[0].message.content
        
        # Display the response with typing effect
        message_placeholder = st.empty()
        full_response = ""
        
        # Split response into words for typing effect
        words = answer.split()
        for i, word in enumerate(words):
            full_response += word + " "
            # Show typing cursor only on the last word
            display_text = full_response + ("▌" if i < len(words) - 1 else "")
            message_placeholder.markdown(display_text)
            time.sleep(0.03)
        
        # Final display without cursor, properly formatted
        message_placeholder.markdown(answer)
    
    # Add assistant response to chat history
    st.session_state.messages.append({"role": "assistant", "content": answer})
