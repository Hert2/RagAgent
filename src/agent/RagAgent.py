from langchain.agents import create_agent
from langchain_openai import ChatOpenAI
import os
from dotenv import load_dotenv
from tool.RagTools import file_search
load_dotenv()
tools=[file_search,]
MODEL_ID=os.getenv("MODEL_ID")
API_KEY=os.getenv("API_KEY")
BASE_URL=os.getenv("BASE_URL")
llm = ChatOpenAI(
    temperature=0,
    model=MODEL_ID, 
    api_key= API_KEY,
    base_url=BASE_URL   
)
agent = create_agent(
        model=llm,
        tools=tools,
        system_prompt="""你是一个人工智能助手，协助用户进行各种任务。你可以使用工具来帮助用户."""
    )