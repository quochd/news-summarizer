from typing import TypedDict, List
from langgraph.graph import StateGraph, START, END

class PipelineState(TypedDict):
    task_complete: bool

def create_pipeline_graph():
    # Khởi tạo StateGraph
    workflow = StateGraph(PipelineState)

    # Node rỗng để mô phỏng luồng
    def process_step(state): return {"task_complete": True}

    workflow.add_node("rss_to_filter", process_step)
    workflow.add_node("filter_to_summarize", process_step)
    workflow.add_node("summarize_to_save", process_step)

    workflow.add_edge(START, "rss_to_filter")
    workflow.add_edge("rss_to_filter", "filter_to_summarize")
    workflow.add_edge("filter_to_summarize", "summarize_to_save")
    workflow.add_edge("summarize_to_save", END)

    app = workflow.compile()
    print("--- Pipeline Graph created successfully ---")
    
    # In ra sơ đồ dạng text (Vì Python 3.12 đôi khi khó cài Graphviz ngay lập tức)
    print("[Start] -> Load RSS -> Filter -> Summarize -> Save -> [End]")
    return app