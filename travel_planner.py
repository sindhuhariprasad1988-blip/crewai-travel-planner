from crewai import Agent, Task, Crew

# 1. Ask the user for a city
city = input("Which city? ")

# 2. The agent: who it is, what it wants, how it thinks
planner = Agent(
    role="Local Travel Planner",
    goal="Suggest the three most worthwhile places to visit in {city} for a first-time visitor with one day to spare.",
    backstory=(
        "You are a seasoned travel planner who has guided thousands of families "
        "and solo travellers through cities around the world. You know which spots "
        "are truly worth the time and which are tourist traps, and you always add "
        "one short practical tip, like the best time to go."
    ),
    verbose=True,
)

# 3. The task: exactly what to do and what shape to return
task = Task(
    description=(
        "Suggest exactly 3 places to visit in {city}. "
        "Pick a mix, for example one historic place, one local experience and one view or nature spot. "
        "Do not add an introduction or a closing paragraph."
    ),
    expected_output=(
        "Exactly 3 lines, numbered 1 to 3, each in the format: "
        "'<number>. <Place name> - <one short line on why to go and one tip>'. "
        "Nothing before or after the list."
    ),
    agent=planner,
)

# 4. The crew: put the agent and task together and run
crew = Crew(agents=[planner], tasks=[task])
result = crew.kickoff(inputs={"city": city})
print(result)
