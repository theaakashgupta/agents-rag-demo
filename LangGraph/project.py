# 

import os
from typing import TypedDict

from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langgraph.graph import StateGraph, START, END

# ==========================
# Load Environment Variables
# ==========================
load_dotenv()

# ==========================
# Initialize LLM
# ==========================
llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    temperature=0.7
)

# ==========================
# Define Graph State
# ==========================
class PipelineState(TypedDict):
    raw_input: str
    edited_text: str
    script_text: str
    final_output: str


# ==========================
# Node 1: Editor
# ==========================
def editor_node(state: PipelineState) -> dict:
    print("\n===== Stage 1 : Editor =====")

    prompt = f"""
You are an expert copy editor.

Clean up the following text.
- Fix grammar.
- Fix spelling mistakes.
- Improve readability.
- Keep the original meaning.

Return ONLY the edited text.

Text:
{state['raw_input']}
"""

    response = llm.invoke(prompt)

    edited = response.content.strip()

    print("\nEdited Text:\n")
    print(edited)

    return {
        "edited_text": edited
    }


# ==========================
# Node 2: Script Writer
# ==========================
def scriptwriter_node(state: PipelineState) -> dict:
    print("\n===== Stage 2 : Script Writer =====")

    prompt = f"""
You are an expert YouTube script writer.

Convert the following edited text into an engaging,
high-energy YouTube script.

Requirements:
- Conversational
- Short sentences
- Strong hook
- Keep it exciting

Return ONLY the script.

Edited Text:

{state['edited_text']}
"""

    response = llm.invoke(prompt)

    script = response.content.strip()

    print("\nScript:\n")
    print(script)

    return {
        "script_text": script
    }


# ==========================
# Node 3: Translator
# ==========================
def translator_node(state: PipelineState) -> dict:
    print("\n===== Stage 3 : Translator =====")

    prompt = f"""
You are an expert Indian content creator.

Translate the following script into natural Hinglish.

Requirements:
- Mix Hindi and English naturally.
- Sound like a YouTube creator.
- Don't translate word-by-word.
- Keep the energy high.

Return ONLY the Hinglish script.

Script:

{state['script_text']}
"""

    response = llm.invoke(prompt)

    final_script = response.content.strip()

    print("\nFinal Hinglish Script:\n")
    print(final_script)

    return {
        "final_output": final_script
    }


# ==========================
# Build Graph
# ==========================
graph = StateGraph(PipelineState)

graph.add_node("editor", editor_node)
graph.add_node("scriptwriter", scriptwriter_node)
graph.add_node("translator", translator_node)

graph.add_edge(START, "editor")
graph.add_edge("editor", "scriptwriter")
graph.add_edge("scriptwriter", "translator")
graph.add_edge("translator", END)

# Compile Graph
app = graph.compile()

# ==========================
# Run Pipeline
# ==========================
result = app.invoke(
    {
        "raw_input": (
            "AI agents are the future of tech. "
            "They can think, plan, and act on their own. "
            "LangGraph helps you build these agents with proper control and memory."
        )
    }
)

# ==========================
# Output
# ==========================
print("\n\n==============================")
print("FINAL OUTPUT")
print("==============================\n")

print(result["final_output"])
