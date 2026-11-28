# Interview-Question-Creator-Project



## How to run ?

### 1- Create an environment and activate it -> Download packages

using pip:
```
python -m venv .venv

.venv\Scripts\Activate.ps1

pip install .

```

using uv:
```
# Dont't have uv : install uv
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"

uv sync
uv sync --no-dev
```

### 2- run local server

```
cd project
uvicorn main:app --reload
```

Then open:
    http://127.0.0.1:8000

Interactive docs:
    http://127.0.0.1:8000/docs

## Tech Features:
	- Ollama Model (local)
	- Embedding Model
	- FAISS vector database
	- Fast API
	- langChain
	  
## Workflow
    - using Fast Api to create our API
    - upload a pdf file and generating results in txt file

    Details:
	- loading pdf file
	- collect docs and create our context
    - making sure context tokens not exceeds MAX TOKENS
    - create prompt and refine prompt for extracting Questions
    - creating chain to give prompt to LLM
    - get the Questions
    - chunking file and embedding
    - use FAISS (vector database)
    - use it as Retriver
    - send Question by Question to LLM and get Answers
    - save result :  Questions + Answers in TXT file