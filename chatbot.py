from crewai import Agent,Task,Crew,LLM

llm = LLM(model="groq/llama-3.1-8b-instant",api_key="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")

story_agent = Agent(
    role = "storyteller",
    goal = "tell a story of latest discovery in space that could develope intrest in science and nature an make it intresting",
    backstory = "there is a youtue channel named zemtv,you have to explain the story the way he explains!",
    llm = llm


)

story_task = Task(
    description = "create a 50 lines story!",
    expected_output = "there is a youtue channel named zemtv,you have to explain the story the way he explains!, and in Roman urdu means you write urdu with english alphabeds! ",
    agent = story_agent

)

crew = Crew(
    agents=[story_agent],
    tasks= [story_task],
)

result=crew.kickoff()

print(result)
