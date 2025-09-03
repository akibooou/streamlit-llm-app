from dotenv import load_dotenv
load_dotenv()

import streamlit as st
from langchain.chat_models import ChatOpenAI
from langchain.schema import SystemMessage, HumanMessage
import os

openai_api_key = os.getenv("OPENAI_API_KEY")
llm = ChatOpenAI(openai_api_key=openai_api_key)

st.title("Lesson21 提出課題")
st.write("このWebアプリは、選択した専門家の視点で入力した質問に回答します。\n\n【使い方】\n1. 専門家の種類を選択してください。\n2. 質問内容を入力してください。\n3. 実行ボタンを押すと、AIが専門家として回答します。")

# 専門家の種類をラジオボタンで選択
expert_type = st.radio(
    "専門家の種類を選択してください。",
    ["医療の専門家", "法律の専門家", "ITの専門家"]
)

# 入力フォーム（1つ）
input_text = st.text_input("質問内容を入力してください。")

# LLMに渡す関数
def ask_expert(input_text, expert_type):
    system_messages = {
        "医療の専門家": "あなたは医療分野の専門家です。専門的かつ分かりやすく回答してください。",
        "法律の専門家": "あなたは法律分野の専門家です。専門的かつ分かりやすく回答してください。",
        "ITの専門家": "あなたはIT分野の専門家です。専門的かつ分かりやすく回答してください。"
    }
    system_message = system_messages.get(expert_type, "あなたは有能な専門家です。")
    messages = [
        SystemMessage(content=system_message),
        HumanMessage(content=input_text)
    ]
    result = llm(messages)
    return result.content

if st.button("実行"):
    st.divider()
    if input_text:
        answer = ask_expert(input_text, expert_type)
        st.write(f"{answer}")
    else:
        st.error("質問内容を入力してください。")