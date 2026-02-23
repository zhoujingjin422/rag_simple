Project: RAG Simple

Purpose
- Upload PDFs, embed them to a local Chroma store, and answer questions using a retriever + LLM.

Quick start
1. Create and activate a virtual environment (recommended):

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

2. Install dependencies:

```powershell
python -m pip install -r requirements.txt
```

3. Copy `.env.example` to `.env` or set the environment variables; set `DEEPSEEK_API_KEY` (or `OPENAI_API_KEY`) and confirm your provider's `EMBEDDING_MODEL` / `LLM_MODEL` names.

4. Run the app:

```powershell
uvicorn app:app --reload
```

Notes
- If you previously exposed an API key in source control, rotate/revoke it immediately.
- If you use Deepseek's OpenAI-compatible API, ensure `OPENAI_API_BASE` (or the `base_url` used in code) and model names match Deepseek documentation. A 404 from the embeddings endpoint usually means the model name or base URL is incorrect or the key lacks access.
- After starting the server, POST a PDF to `/upload_pdf` and then GET `/ask?q=your+question`.
