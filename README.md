# PlacementPilot

A multi-agent system that compares a resume with a job description,
researches the company and writes a readiness report with sources.

## Workflow

```mermaid
flowchart LR
  Planner --> Analysis --> Research --> Verify
  Verify -->|too few facts, max 3 tries| Research
  Verify --> Writer
```

## Features
- LangGraph orchestration with shared state
- Skill match score calculated in Python
- Web research with source links
- Verification step with a retry loop
- Fallback to a second model when one is busy
- Streamlit interface

## Run it
1. `python3 -m venv .venv && source .venv/bin/activate`
2. `pip install -r requirements.txt`
3. Create `.env` containing `GEMINI_API_KEY=your_key`
4. `python -m streamlit run app.py`

## Limitations
- Verification checks that a fact matches its source, not that the source is correct.
- Skill matching is based on names and does not measure real ability.
- Free API models can be busy or slow.
- Resume text is sent to the Gemini API.
