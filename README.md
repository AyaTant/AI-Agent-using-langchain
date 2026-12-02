# AI Task Assistant: A LangChain Agent with Google Gemini and Todoist

A command-line AI agent that adds tasks to your Todoist from plain-English messages. It uses **LangChain** to give a **Gemini 2.5 Flash** model a tool it can decide to call, and keeps a running conversation history so follow-up messages have context.

## How it works

1. You type a message such as "remind me to book the dentist, and note it's for Thursday".
2. The model decides whether the request needs the `add_task` tool.
3. If so, it calls the tool with a task title and optional description, which creates the task through the Todoist API.
4. The tool returns a confirmation, the model writes a reply, and the exchange is added to the conversation history.

| Piece | Role |
|---|---|
| `ChatGoogleGenerativeAI` (`gemini-2.5-flash`, temperature 0.3) | The language model |
| `@tool add_task` | Creates a Todoist task with a title and optional description |
| `ChatPromptTemplate` with `MessagesPlaceholder` | System prompt, chat history and the agent's scratchpad |
| `AgentExecutor` | Runs the model-tool loop (`verbose=True` prints each step) |

## Setup

```bash
git clone https://github.com/AyaTant/AI-Agent-using-langchain.git
cd AI-Agent-using-langchain
pip install -r requirements.txt
cp .env.example .env     # add your Gemini and Todoist keys
python main.py
```

You need a [Gemini API key](https://aistudio.google.com/app/apikey) and a [Todoist API token](https://todoist.com/app/settings/integrations/developer). Keys are read from `.env`, which is excluded from version control.

## Limitations and ideas for extending it

- It has one tool (adding tasks). Natural next tools are listing, completing and rescheduling tasks.
- The conversation history lives in memory and resets when the program exits.
- There are no automated tests yet; a good first step is testing the tool function against a mocked Todoist client.
- The agent is built with `create_openai_tools_agent`. For a non-OpenAI model such as Gemini, LangChain's `create_tool_calling_agent` is the better-matched constructor and is worth trying.

## Tech stack

Python, LangChain, Google Gemini (`langchain-google-genai`), Todoist API, python-dotenv.
