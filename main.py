from agents import Agent, Runner, tool, RunConfig, OpenAIChatCompletionsModel, AsyncOpenAI
from dotenv import load_dotenv
import os
from tools import get_weather

load_dotenv()
gemini_api_key = os.getenv("GEMINI_API_KEY")

if not gemini_api_key:
    raise ValueError("GEMINI_API_KEY not found in .env file.")

external_client = AsyncOpenAI(
    api_key=gemini_api_key,
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
)
model = OpenAIChatCompletionsModel(
    model="gemini-2.0-flash",
    openai_client=external_client,
)

config = RunConfig(
    model=model,
    model_provider=external_client,
    tracing_disabled=True,
)


agent = Agent(
    name="Weather Info Agent ",
    instructions="You are a helpful assistant. Use tools to fetch weather when asked about cities.",
    tools=[get_weather], #<---- realtime data with weather api mention in assignment form https://www.weatherapi.com/
    tool_use_behavior='stop_on_first_tool' #<--- i will use this because currentyl i will ask 1 city at a time.
)


def ask_agent(question: str):
    res = Runner.run_sync(
        agent,
        input=question,
        run_config=config,
    )
    print(f"You: {question}")
    print(f"weather_info_agent: {res.final_output}\n")


if __name__ == "__main__":
    user_input=str(input('welcome i am weather info agent, what can i help you, Note:please specify city: '))
    # Three weather info for city all at once
    # ask_agent("Waht is the weather of karachi?")
    ask_agent(user_input)
    # ask_agent("Waht is the weather of seoul?")
