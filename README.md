# Document Intelligence Assistant

A small multi-agent pipeline that ingests unstructured documents (PDF,
DOCX, TXT, EML), classifies them, and extracts structured metadata —
built to demonstrate NLP + Agentic AI skills for AI/ML internship roles.

## How it works
1. **Ingest** (`ingest.py`) — extracts raw text from PDF/DOCX/TXT/EML files.
2. **Agent 1: Classifier** (`agents.py`) — labels the doc (Invoice, Contract,
   Resume, Report, Email, Other).
3. **Agent 2: Metadata Tagger** (`agents.py`) — extracts title, date,
   author/sender, key entities, and a one-line summary as JSON.
4. **Orchestrator** (`orchestrator.py`) — chains the two agents together
   and passes state between them (the "agentic workflow" piece).
5. **CLI** (`main.py`) — run it on one file or a whole folder.

## Setup (run these in a terminal — VS Code's built-in terminal works fine)

1. Install Python 3.10+ if you don't have it.
2. Open this folder in VS Code: `File > Open Folder... > doc-intelligence`
3. Open a terminal inside VS Code: `` Ctrl + ` `` (backtick)
4. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate        # Windows: venv\Scripts\activate
   ```
5. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
6. Get an API key from https://console.anthropic.com/ (or swap `agents.py`
   to use OpenAI if you prefer — just change the client and model call).
7. Create a `.env` file in this folder with:
   ```
   ANTHROPIC_API_KEY=your_key_here
   ```

## Run it

```bash
# Single file
python main.py --file sample_docs/your_file.pdf

# Whole folder
python main.py --folder sample_docs
```

## For your resume / interview
- Mention: "Built a multi-agent document intelligence pipeline using
  Python and Claude API, handling unstructured PDF/email data with
  automated classification and metadata extraction."
- Push this to GitHub with a couple of sample outputs in the README
  so it's demoable in an interview.
