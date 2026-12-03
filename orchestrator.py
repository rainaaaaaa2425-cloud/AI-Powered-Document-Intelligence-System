"""
orchestrator.py
The "agentic" layer: runs Agent 1 (classifier) then Agent 2 (metadata
tagger) on a document, passing state between them. This is a simple
hand-rolled state machine — swap in LangGraph/CrewAI later if you
want a framework name on your resume too, but this is enough to
demonstrate multi-agent orchestration for the project.
"""

from ingest import extract_text
from agents import classify_document, extract_metadata


def run_pipeline(file_path: str) -> dict:
    """Run the full ingest -> classify -> tag pipeline on one file."""
    state = {"file_path": file_path}

    # Step 1: ingest unstructured data
    text = extract_text(file_path)
    state["text_preview"] = text[:200]

    # Step 2: Agent 1 classifies
    category = classify_document(text)
    state["category"] = category

    # Step 3: Agent 2 tags metadata, using Agent 1's output as context
    metadata = extract_metadata(text, category)
    state["metadata"] = metadata

    return state


def run_on_folder(folder_path: str) -> list:
    """Run the pipeline on every supported file in a folder."""
    import os
    results = []
    supported = (".pdf", ".docx", ".txt", ".md", ".eml")
    for fname in sorted(os.listdir(folder_path)):
        if fname.lower().endswith(supported):
            fpath = os.path.join(folder_path, fname)
            print(f"Processing {fname} ...")
            try:
                results.append(run_pipeline(fpath))
            except Exception as e:
                results.append({"file_path": fpath, "error": str(e)})
    return results
