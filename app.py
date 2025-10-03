import os
import requests
import streamlit as st
from dotenv import load_dotenv


load_dotenv()
GROQ_API_KEY = os.getenv('GROQ_API_KEY')
 
st.set_page_config(page_title="Groq Chatbot", layout='wide')

st.title('🤖 Groq chatbot')

st.sidebar.header('settings')
model = st.sidebar.selectbox('Choose AI Model:', ['meta-llama/llama-4-scout-17b-16e-instruct', 'openai/gpt-oss-120b', 'moonshotai/kimi-k2-instruct-0905'])
personality = st.sidebar.selectbox('choose personality: ', ['Math Teacher', 'Doctor', 'Travel Guide', 'Chef', 'Tech Support'])

if 'messages' not in st.session_state:
  st.session_state['messages'] = []
  
def call_groq(model, messages):
  url = "https://api.groq.com/openai/v1/chat/completions"
  headers = {"Authorization": f"Bearer {GROQ_API_KEY}"}
  payload = {
    'model': model,
    'messages': messages
  }
  response = requests.post(url, headers=headers, json=payload)
  if response.status_code == 200:
    return response.json()['choices'][0]['message']['content']
  else:
    return f'API ERROR: {response.text}'
 
user_input = st.chat_input("Type your message...")

if user_input:
  st.session_state['messages'].append({'role': 'user', 'content': user_input})
  messages_with_persona = [
    {'role': 'system', 'content': f'You are a {personality}. Only respond as a {personality} would. Refuse otherwise if it does not correspond to your personality!'} 
  ] + st.session_state['messages']
  reply = call_groq(model, messages_with_persona)
  st.session_state['messages'].append({'role': 'assistant', 'content': reply})


for msg in st.session_state["messages"]:
  if msg["role"] == "user":
      st.chat_message("user").write(msg["content"])
  else:
      st.chat_message("assistant").write(msg["content"])
