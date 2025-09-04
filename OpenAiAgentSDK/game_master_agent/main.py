import os
from dotenv import load_dotenv
from game_tools import roll_dice, generate_event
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





narrator_agent = Agent(
    name = "Narrator Agent",
    instructions = "You narrate the adventure. Ask the player for choise."
)
monster_agent = Agent(
    name = "Monster Agent",
    instructions = "You handle monster encounters using roll_dice and generate_event.",
    tools = [
        roll_dice, generate_event
    ]
)
item_agent = Agent(
    name = "Item Agent",
    instructions = "You provide rewards or items to the played."
)

def main():
    print("\n Welcome to Fantasy Game!")
    choice = input("Do you enter the forest or turn back: ")

    result1 = Runner.run_sync(narrator_agent, choice, run_config=config)
    print("\n Story:", result1.final_output)

    result2 = Runner.run_sync(monster_agent, "Start Encounter", run_config=config)
    print("\n Encounter:", result2.final_output)

    result3 = Runner.run_sync(item_agent, "Give Reward", run_config=config)
    print("\n Reward:", result3.final_output)
    
if __name__ == "__main__":
    main()
