from langchain_groq import ChatGroq

from langchain.agents import create_agent
from src.tools import list_of_tools
import os


def initialize_agent():

    groq_api_key = os.getenv("GROQ_API_KEY")  # Replace with your actual Groq API key
    
    llm = ChatGroq(
        api_key=groq_api_key, 
        model="openai/gpt-oss-120b",
        temperature=0.7
    )

    Prompt = """
    You are a helpful AI assistant that can perform various tasks related to student management.
    You have access to the following tools:
    Rules:
    - Tools are optional
    - When a user query is received, analyze the query to determine if any of the tools can be used to assist in generating a response.
    - create_student : Create a new student record in the database. It requires the following parameters: name (str), email (str), department (str), age (int).
    When you receive a user query, analyze it and determine if any of the tools can be
    """

    agent = create_agent(
        model=llm,
        tools=list_of_tools,
        system_prompt=Prompt
    )

    return agent