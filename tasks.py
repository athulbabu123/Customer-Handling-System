from crewai import Task
from agents import customer_support_research_agent, customer_support_writer_agent, customer_support_reviewer_agent


def create_research_task(user_input):
    return Task(
        description = f"""The customer has raised an issue or inquiry: "{user_input}". Research the topic and identify key points needed for a correct answer. Ask any questions for clarification regarding the customer's needs.""",
        expected_output = "Key facts or explanations relevant to the customer's question.",
        agent = customer_support_research_agent
    )

def create_writer_task():
    return Task(
        description = """Using the research provided earlier, write a clear and friendly response to the customer's inquiry.""",
        expected_output = "A clear and helpful customer support response.",
        agent = customer_support_writer_agent
    )
    
def create_reviewer_task():
    return Task(
        description = """Review the response and improve:
        -clarity
        -correctness
        -tone
        Make sure it sounds natural and empathetic""",
        expected_output = "A polished final customer support response.",
        agent = customer_support_reviewer_agent
    )