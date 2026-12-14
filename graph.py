from dotenv import load_dotenv
load_dotenv()
import operator
from typing import Annotated

from langchain_core.messages import AIMessage
from langgraph.graph import END, START, MessagesState, StateGraph

from Agent.coding_agent import coding_agent
from Agent.testing_agent import testing_agent




class AgentState(MessagesState):
    files_changed: Annotated[list[str], operator.add]
    last_build_ok: bool | None

def make_node(agent, name: str):
    def node(state: MessagesState) -> dict:
        result = agent.invoke({"messages": state["messages"]})
        final = result["messages"][-1]
        return {"messages": [AIMessage(content=final.content, name=name)]}

    return node

builder = StateGraph(MessagesState)
builder.add_node("coding_agent", make_node(coding_agent, "coding_agent"))
builder.add_node("testing_agent", make_node(testing_agent, "testing_agent"))
builder.add_edge(START, "coding_agent")
builder.add_edge("coding_agent", "testing_agent")
builder.add_edge("testing_agent", END)

graph = builder.compile()



if __name__ == "__main__":
    request = input("Request: ")
    for chunk in graph.stream({"messages": [("user", request)]}, stream_mode="updates"):
        for node_name, update in chunk.items():
            print(f"\n[{node_name}]")
            print(update["messages"][-1].text)