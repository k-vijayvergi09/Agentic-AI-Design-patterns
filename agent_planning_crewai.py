from crewai import Agent, Task, Crew, Process, LLM
import os

from config import get_env

api_key = get_env("OPENAI_API_KEY")
if api_key:
    os.environ["OPENAI_API_KEY"] = api_key

try:
    llm = LLM(model="gpt-4o-mini", temperature=0)
    print(f"Language model initialized: {llm.model}")
except Exception as e:
    print(f"Error initializing language model: {e}")
    llm = None

planner_writer_agent = Agent(
    role='Article Planner and Writer',
    goal='Plan and then write a concise, engaging summary on a specific topic.',
    backstory=(
        'You are an expert technical writer and content strategist.'
        'Your strength lies in creating a clear, actionable plan before writing,'
        'ensuring the final summary is both informative and easy to digest.'
    ),
    verbose=True,
    allow_delegation=False,
    llm=llm
)

topic = "The importance of Reinforcement Learning in AI"
high_level_task = Task(
    description=(f"1. Create a bullet-point plan for a summary on the topic:'{topic}'.\n"
                 f"2. Write the summary based on your plan, keeping it around 200 words."
                 ),
    expected_output=(
        "A final report containing two distinct sections:\n\n"
        "### Plan\n"
        "- A bulleted list outlining the main points of the summary.\n\n"
        "### Summary\n"
        "- A concise, engaging summary of the topic, approximately 200 words in length."
    ),
    agent=planner_writer_agent
)

crew = Crew(
    agents=[planner_writer_agent],
    tasks=[high_level_task],
    process=Process.sequential
)

def main():
    if not llm:
        print("Language model is not initialized. Exiting.")
        return

    print("##Running the planning and writing task##")
    try:
        result = crew.kickoff()
        print("\n##Task completed. Final output:##")
        print(result)
    except Exception as e:
        print(f"Crew execution failed: {e}")


if __name__ == "__main__":
    main()
