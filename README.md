# agents-rag-demo: LangGraph experiments

Small LangGraph projects built while learning agent workflows with LLMs. Uses Groq (Llama 3.3 70B) for generation, plus FAISS and Hugging Face embeddings for retrieval.

## What is inside (`LangGraph/`)

- `app.py`: a Streamlit "College Assistant" chatbot. It answers questions from PDFs (an academics handbook and a fee structure) using a LangGraph RAG flow.
- `conditional_Rag.py`: conditional RAG graph. Builds a retriever from a PDF and routes the question through graph nodes.
- `project.py`: a multi-step pipeline (editor, then script writer) built as a LangGraph state graph.
- `iterative_tool.py`, `parallel_reducer.py`, `states.py`: smaller examples of loops, parallel branches with reducers, and graph state.
- `academics_handbook.pdf`, `fee_structure.pdf`: fictional sample documents for the demo assistant (invented college, policies and fees).

## Setup

```bash
cd LangGraph
pip install -r requirements.txt
```

Create a `.env` file (never commit it):

```
GROQ_API_KEY=your_key_here
```

Run the assistant:

```bash
streamlit run app.py
```

## Stack

Python, LangGraph, LangChain, Groq, FAISS, sentence-transformers (all-MiniLM-L6-v2), Streamlit.

## License

MIT, see [LICENSE](LICENSE).
