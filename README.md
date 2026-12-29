# PlacementPilot

A multi-agent system that compares a resume with a job description,
researches the company and writes a readiness report with sources.

## Demo video
[![Watch the PlacementPilot demo](https://img.youtube.com/vi/VIDEO_ID/hqdefault.jpg)](https://youtu.be/aUAf1ZbMuK8)

## Workflow

```mermaid
flowchart TD
  IN(["Resume + Company + Job description"])
  P["<b>1. Planner</b><br/>Reads the job requirements"]
  A["<b>2. Analysis</b><br/>Scores the skill match"]
  R["<b>3. Research</b><br/>Searches the web"]
  V{"<b>4. Verification</b><br/>Enough supported facts?"}
  W["<b>5. Writer</b><br/>Creates report and study plan"]
  OUT(["Readiness report with sources"])

  IN --> P --> A --> R --> V
  V -- "No: retry, max 3 tries" --> R
  V -- "Yes, or tries used up" --> W --> OUT

  classDef io fill:#1f2937,stroke:#9ca3af,color:#fff
  classDef agent fill:#4c3fb1,stroke:#a78bfa,color:#fff
  classDef check fill:#92580c,stroke:#fbbf24,color:#fff
  class IN,OUT io
  class P,A,R,W agent
  class V check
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
