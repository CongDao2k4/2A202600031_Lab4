from typing import Annotated
from typing_extensions import TypedDict
from langgraph.graph import StateGraph, START, END 
from langgraph.graph.message import add_messages
from langgraph.prebuilt import ToolNode, tools_condition 
from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage
from tools import search_flights, search_hotels, calculate_budget 
from dotenv import load_dotenv

load_dotenv()

# 1. Đọc System Prompt
with open("system_prompt.txt", "r", encoding="utf-8") as f: 
    SYSTEM_PROMPT = f.read()

# 2. Khai báo State
class AgentState(TypedDict):
    messages: Annotated[list, add_messages]

# 3. Khởi tạo LLM và Tools
tools_list = [search_flights, search_hotels, calculate_budget] 
llm = ChatOpenAI(model="gpt-4o-mini")
llm_with_tools = llm.bind_tools(tools_list)

# 4. Agent Node
def agent_node(state: AgentState): 
    messages = state["messages"]
    
    # Đảm bảo có SystemMessage ở đầuss
    if not messages or not isinstance(messages[0], SystemMessage):
        messages = [SystemMessage(content=SYSTEM_PROMPT)] + messages 
    response = llm_with_tools.invoke(messages)

    # === LOGGING ===
    if response.tool_calls:
        for tc in response.tool_calls:
            print(f"Gọi tool: {tc['name']}({tc['args']})")
    else:
        print(f"Trả lời trực tiếp") 
    return {"messages": [response]}

# 5. Xây dựng Graph
builder = StateGraph(AgentState) 
builder.add_node("agent", agent_node)

tool_node = ToolNode(tools_list) 
builder.add_node("tools", tool_node)

# TODO: Sinh viên khai báo edges 
builder.add_edge(START, "agent")
builder.add_conditional_edges("agent", tools_condition) 
builder.add_edge("tools", "agent")

graph = builder.compile()

def process_test(test_input):
    print("\nBạn:", test_input)
    print("TravelBuddy đang suy nghĩ...")
    result = graph.invoke({"messages": [HumanMessage(content=test_input)]})
    final = result["messages"][-1]
    print(f"\nTravelBuddy: {final.content}")

# 6. Chat loop
if __name__ == "__main__": 
    print("=" * 60)
    print("TravelBuddy — Trợ lý Du lịch Thông minh")
    print(" Gõ 'quit' để thoát") 
    print("=" * 60)

    import sys
    if len(sys.argv) > 1 and sys.argv[1] == '--test':
        # Chạy tự động test mode
        tests = [
            "Xin chào! Tôi đang muốn đi du lịch nhưng chưa biết đi đâu.",
            "Tìm giúp tôi chuyến bay từ Hà Nội đi Đà Nẵng",
            "Tôi ở Hà Nội, muốn đi Phú Quốc 2 đêm, budget 5 triệu. Tư vấn giúp!",
            "Tôi muốn đặt khách sạn",
            "Giải giúp tôi bài tập lập trình Python về linked list"
        ]
        for t in tests:
            process_test(t)
            print("-" * 50)
        sys.exit(0)

    while True:
        try:
            user_input = input("\nBạn: ").strip()
            if user_input.lower() in ("quit", "exit", "q"): 
                break

            print("\nTravelBuddy đang suy nghĩ...")
            result = graph.invoke({"messages": [("human", user_input)]}) 
            final = result["messages"][-1]
            print(f"\nTravelBuddy: {final.content}")
        except KeyboardInterrupt:
            break
        except Exception as e:
            print("Lỗi:", e)
