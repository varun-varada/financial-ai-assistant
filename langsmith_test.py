from dotenv import load_dotenv
import os

# must load .env before other libs
load_dotenv()

# LangSmith tracing envs (exact names)
os.environ["LANGCHAIN_TRACING_V2"] = "true"
os.environ["LANGCHAIN_API_KEY"] = os.getenv("LANGCHAIN_API_KEY", "")
os.environ["LANGCHAIN_PROJECT"] = "test-project"

# Groq API key (required by the ChatGroq LLM wrapper)
os.environ["GROQ_API_KEY"] = os.getenv("GROQ_API_KEY", "")

# import the langchain community Groq wrapper
# from langchain_community.llms import ChatGroq
from langchain_groq import ChatGroq


# create LLM (use the model id you verified in Groq console)
llm = ChatGroq(model="moonshotai/kimi-k2-instruct")

# use __call__ to get a string result
resp = llm.invoke("Say hi")
print("LLM responded:", resp.content)
