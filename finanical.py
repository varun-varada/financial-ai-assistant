from phi.agent import Agent
from phi.model.groq import Groq
from phi.tools.yfinance import YFinanceTools
from phi.tools.duckduckgo import DuckDuckGo
from dotenv import load_dotenv
import os           
load_dotenv()


phi_key=os.environ["PHI_API_KEY"] = os.getenv("Phi_Api_Key")
groq_key=os.environ["GROQ_API_KEY"] = os.getenv("Groq_Api_key")

print("PHI_API_KEY loaded:", bool(phi_key))
print("GROQ_API_KEY loaded:", bool(groq_key))


groq_model_id="moonshotai/kimi-k2-instruct"
web_search_tool=Agent(
    model=Groq(model=groq_model_id),
    name="Web Search Expert",
    role="Search the web to find relevant information to answer user queries.",
    tools=[DuckDuckGo()],
    instructions=["Always use the web search tool to find up-to-date information."],
    show_tool_calls=True,
    markdown=True,
)

finanical_api=Agent(
    model=Groq(model=groq_model_id),
    name="Financial Expert",
    role="Provide accurate and detailed financial information and analysis.",
    tools=[YFinanceTools(stock_price=True,analyst_recommendations=True,stock_fundamentals=True,company_info=True)],
    instructions=["Utilize the financial API tool to fetch real-time financial data.,Use tables to display the data clearly."],
    show_tool_calls=True,
    markdown=True,
)


multi_ai_agent=Agent(
    team=[web_search_tool,finanical_api],
    instructions=["Always include source","use table to display data clearly"],
    show_tool_calls=True,
    markdown=True,
)

multi_ai_agent.print_response("Summarize the current stock price and recent performance of Apple Inc. and provide any recent news about the company.",Stream=True)

