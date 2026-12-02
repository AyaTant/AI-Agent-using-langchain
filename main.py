from dotenv import load_dotenv
import os
from langchain_core.messages import HumanMessage, AIMessage
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.tools import tool
from langchain.agents import create_openai_tools_agent, AgentExecutor
load_dotenv()
from todoist_api_python.api import TodoistAPI

todoist_api_key = os.getenv("TODOIST_API_KEY")
gemini_api_key = os.getenv("GEMINI_API_KEY")

todoist = TodoistAPI(todoist_api_key)

#print(todoist_api_key)
#print(gemini_api_key)

@tool 
def add_task(task, description=None):
    """Add a new task to the user's task list. Use this when the user wants to add or create a task """
    todoist.add_task(content=task,
                     description=description)
    return f"Task added: {task}"


tools=[add_task]

llm = ChatGoogleGenerativeAI(
    model='gemini-2.5-flash',
    google_api_key=gemini_api_key,
    temperature=0.3
)
system_prompt = "You are a helpful assistant. You help the user add tasks to their Todoist."

prompt = ChatPromptTemplate([("system",system_prompt),
                             MessagesPlaceholder("history"),
                             ("user","{input}"),
                             MessagesPlaceholder("agent_scratchpad")
                             
                             ])

#chain = prompt | llm | StrOutputParser()
#print(chain)
agent = create_openai_tools_agent(llm,tools,prompt)
agent_executor = AgentExecutor(agent=agent,tools=tools,verbose=True)
#response = chain.invoke({"input":user_input})
#response = agent_executor.invoke({"input":user_input})

history = []
while True:
    user_input = input("You: ")
    response = agent_executor.invoke({"input":user_input, "history":history})
    print(response['output']) 
    history.append(HumanMessage(content=user_input))
    history.append(AIMessage(content=response['output']))
