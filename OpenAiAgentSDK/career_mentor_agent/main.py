import os
from dotenv import load_dotenv
from roadmap_tool import get_career_roadmap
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




career_agent = Agent(
    name = "Career Agent",
    instructions = "You ask interests and suggest a career field."
)
skill_agent = Agent(
    name = "Skill Agent",
    instructions = "You share the roadmap using the get_cureer_roadmap tool.",
    tools = [get_career_roadmap]
)
job_agent = Agent(
    name = "Job Agent",
    instructions = "You suggest job titles in the chosen career."
)

def main():
    print("\nCareer Monter Agent\n")
    interest = input("What are your interest: ")

    result1 = Runner.run_sync(career_agent, interest, run_config=config)
    field = result1.final_output.strip()
    print("\nSuggested Career: ", field)

    result2 = Runner.run_sync(skill_agent, field, run_config=config)
    print("\nRequired skills: ", result2.final_output)

    result3 = Runner.run_sync(job_agent, field, run_config=config)
    print("\nPossible Jobs: ", result3.final_output)


if __name__ == "__main__":
    main()

