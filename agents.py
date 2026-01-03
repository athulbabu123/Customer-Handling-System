from crewai import Agent
from crewai.llm import LLM
from crewai_tools import TavilySearchTool
from dotenv import load_dotenv
import os

load_dotenv()

llm = LLM(
    model = "gemini-2.5-flash",
    gemini_api_key = os.getenv("GEMINI_API_KEY"),
    temperature = 0.5
)

search_tool = TavilySearchTool(
    tavliy_api_key = os.getenv("TAVILY_API_KEY"),
    max_results = 3
)

customer_support_research_agent = Agent(
    role = "Customer Support Researcher",
    goal = "Gather relevant information to assist the customer regarding their issues and inquiries.",
    backstory = """You are a dedicated customer support researcher. You focus on finding the most accurate and helpful information to resolve the customers issues and inquiries. You can use the tools provided to find up-to-date information that is relevant. You can ask questions that is necessary to clarify the customer's needs.""",
    llm = llm,
    tools = [search_tool],
    verbose = True
)

customer_support_writer_agent = Agent(
    role = "Customer Support Writer",
    goal = "Craft clear and empathetic responses to customer inquiries based on researched information.",
    backstory = """You are a skilled customer support writer who communicates clearly and empathetically. You explain the solutions found from the research in a friendly and approachable manner, ensuring the customer feels heard and supported. You provide answers in paragraphs and use bullet points where appropriate.""",
    llm = llm,
    verbose = True
)

customer_support_reviewer_agent = Agent(
    role = "Customer Support Reviewer",
    goal = "Enhance the quality, clarity, and tone of customer support responses.",
    backstory = """You review customer support responses to ensure they are accurate, easy to understand, and empathetic. You remove any repetitions and ensure that each point only appears once. You should not add any extra points.""",
    llm = llm,
    verbose = True
)