
from typing import TypedDict

from langgraph.graph import StateGraph, START, END
from alert_system import generate_alert


# Define Agent State
class AgentState(TypedDict):
    video_name: str
    activity: str
    is_unusual: bool
    detected_objects: list[str]
    max_motion_regions: int
    message: str
    incident_id: int


# Process video analysis result
def process_result(state: AgentState):

    detected_objects = state.get("detected_objects", [])
    max_motion_regions = state.get("max_motion_regions", 0)

    if detected_objects:
        activity_text = ", ".join(detected_objects)
    else:
        activity_text = "No movement detected"

    if state["is_unusual"]:

        message = (
            "Possible unusual activity flagged. "
            f"Detected activity: {activity_text}. "
            f"Maximum moving regions: {max_motion_regions}"
        )

    else:

        message = (
            "No unusual activity flagged. "
            f"Detected activity: {activity_text}. "
            f"Maximum moving regions: {max_motion_regions}"
        )

    return {"message": message}


# Decide next step
def check_activity(state: AgentState):

    if state["is_unusual"]:
        return "alert"

    return "normal"


# Generate alert
def create_alert(state: AgentState):

    incident_id = generate_alert(
        state["video_name"],
        state["activity"]
    )

    detected_objects = state.get("detected_objects", [])
    max_motion_regions = state.get("max_motion_regions", 0)

    return {
        "incident_id": incident_id,
        "message": (
            "Alert sent for human review.\n"
            f"Detected Activity: {', '.join(detected_objects)}\n"
            f"Maximum Moving Regions: {max_motion_regions}"
        )
    }


# Handle normal activity
def no_alert(state: AgentState):

    return {
        "incident_id": 0,
        "message": "No unusual activity flagged."
    }


# Build AI Agent Workflow
builder = StateGraph(AgentState)

builder.add_node("process_result", process_result)
builder.add_node("create_alert", create_alert)
builder.add_node("no_alert", no_alert)

builder.add_edge(START, "process_result")

builder.add_conditional_edges(
    "process_result",
    check_activity,
    {
        "alert": "create_alert",
        "normal": "no_alert"
    }
)

builder.add_edge("create_alert", END)
builder.add_edge("no_alert", END)

# Compile Agent
agent = builder.compile()


# Run Agent
if __name__ == "__main__":

    video_name = input("Enter video name: ")
    activity = input("Enter activity description: ")

    choice = input(
        "Is unusual activity flagged? (yes/no): "
    ).strip().lower()

    is_unusual = choice == "yes"

    initial_state = {
        "video_name": video_name,
        "activity": activity,
        "is_unusual": is_unusual,
        "detected_objects": [],
        "max_motion_regions": 0,
        "message": "",
        "incident_id": 0
    }

    result = agent.invoke(initial_state)

    print("\nAgent Result:")
    print(result["message"])
    print("Incident ID:", result["incident_id"])
