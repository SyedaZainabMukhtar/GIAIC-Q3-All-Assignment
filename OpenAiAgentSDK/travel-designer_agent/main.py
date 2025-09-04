import os
from dotenv import load_dotenv
from travel_tools import get_flights, suggest_hotels
from agents import Agent, Runner, OpenAIChatCompletionsModel, AsyncOpenAI, RunConfig

load_dotenv()


# -----------------------This is Gemini configuration code---------------------------------
gemini_api_key = os.getenv('GEMINI_API_KEY')
if not gemini_api_key:
    raise ValueError("GEMINI_API_KEY environment variable is not set.")

external_client = AsyncOpenAI(
    api_key=gemini_api_key,
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
)

model = OpenAIChatCompletionsModel(
    model="gemini-2.0-flash",
    openai_client=external_client
)

config = RunConfig(
    model=model,
    model_provider=external_client,
    tracing_disabled=True
)



destination_agent = Agent(
    name = "Destination Agent",
    instructions = "You recommend travel destinations based on user's mood."
)
booking_agent = Agent(
    name = "Booking Agent",
    instructions = "You give flight and hotel info using tools.",
    tools = [
        get_flights, suggest_hotels
    ] 
)
explore_agent = Agent(
    name = "Explore Agent",
    instructions = "You suggest food & places to explore in the destination."
)


def main():
    print("\nAI Travel Designer!\n")
    mood = input("What's your travel mood (Relaxing/Adventure/etc.): ")

    result1 = Runner.run_sync(destination_agent, mood, run_config=config)
    dest = result1.final_output.strip()
    print("\nDestination Suggest: ", dest)
    
    result2 = Runner.run_sync(booking_agent, dest, run_config=config)
    print("\nBooking Info: ", result2.final_output)

    result3 = Runner.run_sync(explore_agent, dest, run_config=config)
    print("\nExplore Tips: ", result3.final_output)


if __name__ == "__main__":
    main()
