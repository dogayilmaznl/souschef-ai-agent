import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv(".env", override="True")


llm = ChatGroq(model_name="llama-3.1-8b-instant", temperature=0.3)
llmReasoning = ChatGroq(model_name="qwen/qwen3-32b", temperature=0.3)
