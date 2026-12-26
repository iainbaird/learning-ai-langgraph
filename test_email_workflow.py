# Test a LangGraph workflow for processing vehicle leasing emails.

from typing import TypedDict, NotRequired
from langgraph.graph import StateGraph, START, END
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langfuse.langchain import CallbackHandler
from langfuse import get_client


class EmailState(TypedDict):
    sender: str
    subject: str
    email_body: str
    classification: NotRequired[str]
    draft_response: NotRequired[str]

load_dotenv()
langfuse_handler = CallbackHandler()

llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0
)

def read_email(state: EmailState):
    print("\nReading incoming email")
    print(f"From: {state['sender']}")
    print(f"Subject: {state['subject']}")
    print(f"Body: {state['email_body']}")

    return {}

def classify_email(state: EmailState):
    prompt = f"""
    Classify the following email as spam or legitimate.

    Subject: {state['subject']}
    Body: {state['email_body']}

    Return only 'spam' or 'legitimate'.
    """

    response = llm.invoke(prompt)
    classification = response.content.strip().lower()

    print(f"\nClassification: {classification}")

    return {"classification": classification}

def route_email(state: EmailState):
    if state["classification"] == "legitimate":
        return "draft_response"

    return "flag_email"

def draft_response(state: EmailState):
    prompt = f"""
    You are a customer service assistant for a vehicle leasing company.

    Draft a professional response to the following email.

    Subject: {state['subject']}
    Body: {state['email_body']}

    You have not been provided with company leasing policies,
    vehicle availability, lease durations or pricing information.

    Do not provide specific figures, ranges or estimates.

    If the customer requests information that is unavailable,
    acknowledge their enquiry and explain that a member of
    staff will confirm the requested details.
    The response will be reviewed by a member of staff.
    """

    response = llm.invoke(prompt)
    draft = response.content.strip()

    print("\nResponse drafted successfully")

    return {"draft_response": draft}

def flag_email(state: EmailState):
    print("\nEmail flagged for review")
    print(f"Classification: {state['classification']}")

    return {}

def staff_review(state: EmailState):
    print("\nEmail forwarded for staff review")
    print(f"Customer: {state['sender']}")
    print(f"Subject: {state['subject']}")
    print(f"\nProposed response:\n{state['draft_response']}")

    return {}

graph = StateGraph(EmailState)

graph.add_node("read_email", read_email)
graph.add_node("classify_email", classify_email)
graph.add_node("draft_response", draft_response)
graph.add_node("flag_email", flag_email)
graph.add_node("staff_review", staff_review)

graph.add_edge(START, "read_email")
graph.add_edge("read_email", "classify_email")

graph.add_conditional_edges(
    "classify_email",
    route_email,
    {
        "draft_response": "draft_response",
        "flag_email": "flag_email"
    }
)

graph.add_edge("draft_response", "staff_review")
graph.add_edge("staff_review", END)
graph.add_edge("flag_email", END)

app = graph.compile()

with open("email_workflow.png", "wb") as f:
    f.write(app.get_graph().draw_mermaid_png())

result = app.invoke({
    "sender": "customer@example.com",
    "subject": "Vehicle leasing enquiry",
    "email_body": (
        "I am interested in leasing a Ford Focus. "
        "Could you provide information about available "
        "lease durations and monthly payments?"
    )
}, config={"callbacks": [langfuse_handler]})

get_client().flush()

# Execution flow:
# 1. Initialise state, LLM, nodes and edges.
# 2. Compile and visualise the graph.
# 3. Invoke the graph with a test email.
# 4. Read and classify the email using the LLM.
# 5. Route legitimate emails to response drafting and staff review.
# 6. Flag all other emails for review.
# 7. Terminate and return the final state.
#
# Results:
# - Legitimate email: two LLM calls.
# - Spam email: one LLM call.
# - LLM invented lease durations despite prompt restrictions.
#
#  Key concept:
# LangGraph combines LLM-based decision-making with
# deterministic workflow orchestration. The LLM influences
# the execution path, but the application defines and
# controls the permitted transitions.