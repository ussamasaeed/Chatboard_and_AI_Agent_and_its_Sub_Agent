from langchain.agents import create_agent
from langchain_ollama import ChatOllama

from tools.kaggle_tools import kaggle_search, kaggle_download


llm = ChatOllama(
    model="qwen3:4b",
    temperature=0
)

tools = [
    kaggle_search,
    kaggle_download,
]

agent = create_agent(
    model=llm,
    tools=tools,
)
