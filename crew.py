from crewai import Crew
from tasks import  create_research_task, create_writer_task, create_reviewer_task
from agents import customer_support_research_agent, customer_support_writer_agent, customer_support_reviewer_agent

while True:
    user_input = input("Customer: ").strip()
    
    if user_input.lower() in ["exit", "quit"]:
        print("Exiting")
        break
    
    research_task = create_research_task(user_input)
    writer_task = create_writer_task()
    reviewer_task = create_reviewer_task()
    
    crew = Crew(
        agents = [customer_support_research_agent, customer_support_writer_agent, customer_support_reviewer_agent],
        tasks = [research_task, writer_task, reviewer_task],
        verbose = False
    )
    
    response = crew.kickoff()
    
    print("Response: ",response)