from typing import TypedDict
from pydantic import BaseModel
from pypdf import PdfReader
from langgraph.graph import StateGraph, START, END
from llm import ask

class Plan(BaseModel):
    role: str
    required_skills: list[str]
    needs_study_plan: bool

class Skills(BaseModel):
    skills: list[str]

class Report(BaseModel):
    text: str

class State(TypedDict, total=False):
    question: str
    jd: str
    resume: str
    plan: Plan
    matched: list[str]
    missing: list[str]
    score: int
    report: str

def clean(skill):
    s = skill.lower().replace("-", "").replace(" ", "")
    return {"sklearn": "scikitlearn", "mysql": "sql", "postgresql": "sql"}.get(s, s)

def planner(state):
    print("Planner working...")
    plan = ask(
        "Read the job description and the question. Give the role, the required "
        "technical skills as short names, and whether a study plan would help.\n"
        f"Job: {state['jd']}\nQuestion: {state['question']}", Plan)
    return {"plan": plan}

def analysis(state):
    print("Analysis working...")
    have = ask("List only the technical skills named in this text, as short names:\n"
               + state["resume"], Skills).skills
    mine = {clean(s) for s in have}
    required = state["plan"].required_skills
    matched = [s for s in required if clean(s) in mine]
    missing = [s for s in required if clean(s) not in mine]
    score = round(100 * len(matched) / len(required)) if required else 0
    return {"matched": matched, "missing": missing, "score": score}

