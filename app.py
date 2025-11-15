from dotenv import load_dotenv
import os

# Load .env first
load_dotenv()

# Remove the OpenAI key so Phidata cannot fall back to OpenAI
os.environ.pop("OPENAI_API_KEY", None)

# Set your PHI/GROQ keys (ensure these exist in .env)

os.environ["LANGCHAIN_TRACING_V2"] = "true"
os.environ["LANGCHAIN_API_KEY"] = os.getenv("LANGCHAIN_API_KEY", "")
os.environ["LANGCHAIN_PROJECT"] = "Financial-AI"

os.environ["PHI_API_KEY"] = os.getenv("PHI_API_KEY", "")
os.environ["GROQ_API_KEY"] = os.getenv("GROQ_API_KEY", "")


# --- rest of imports and agent creation after removing OPENAI_API_KEY ---
from phi.agent import Agent
from phi.model.groq import Groq
from phi.tools.yfinance import YFinanceTools
from phi.tools.duckduckgo import DuckDuckGo


MODEL_ID = "moonshotai/kimi-k2-instruct"

web_search_tool = Agent(
    model=Groq(id="moonshotai/kimi-k2-instruct"),
    name="Web Search Expert",
    tools=[DuckDuckGo()],
    markdown=True
)

financial_api = Agent(
    model=Groq(id="moonshotai/kimi-k2-instruct"),
    name="Financial Expert",
    tools=[YFinanceTools(stock_price=True, analyst_recommendations=True, stock_fundamentals=True, company_info=True)],
    markdown=True
)

multi_ai_agent = Agent(
    model=Groq(id="moonshotai/kimi-k2-instruct"),   # ensure top-level model is Groq
    team=[web_search_tool, financial_api],
    markdown=True
)

# debug: print which model is set at top-level and children
print("Top-level model:", multi_ai_agent.model)
print("Child models:", [a.model for a in multi_ai_agent.team])

# run
multi_ai_agent.print_response("Summarize Apple's recent stock price and news.", stream=True)
