import streamlit as st
from pypdf import PdfReader
from agents import app as graph

st.set_page_config(page_title="PlacementPilot", page_icon="🚀", layout="wide")

with st.sidebar:
    st.header("Your details")
    file = st.file_uploader("Resume (PDF)", type="pdf")
    company = st.text_input("Company name", placeholder="e.g. Zoho")
    jd = st.text_area("Job description", height=220)
    go = st.button("Check my readiness", type="primary")

st.title("🚀 PlacementPilot")
st.caption("Five AI agents: Planner → Analysis → Research → Verify → Writer")

LABELS = {"planner": "🧭 Planner read the job",
          "analysis": "📊 Analysis compared your skills",
          "research": "🔎 Research searched the web",
          "verify": "✅ Verification checked the facts",
          "writer": "✍️ Writer prepared the report"}

if go:
    st.session_state.pop("result", None)
    if not (file and company.strip() and jd.strip()):
        st.warning("Please add a resume, company and job description.")
        st.stop()
    resume = "\n".join(p.extract_text() or "" for p in PdfReader(file).pages)
    if not resume.strip():
        st.error("No text found. Use a text PDF, not a scanned image.")
        st.stop()
    result = {"company": company}
    try:
        with st.status("Agents working...", expanded=True) as status:
            inputs = {"question": "Am I ready for this role?", "jd": jd,
                      "company": company, "resume": resume}
            for step in graph.stream(inputs, stream_mode="updates"):
                for agent, data in step.items():
                    st.write(LABELS.get(agent, agent))
                    result.update(data)
            status.update(label="All agents finished", state="complete",
                          expanded=False)
        st.session_state["result"] = result
    except Exception as e:
        st.error(f"Something went wrong: {e}")

r = st.session_state.get("result")
if not r:
    st.info("Add your details in the sidebar to get your readiness report.")
    st.stop()

score = r["score"]
verdict = ("Strong match" if score >= 80
           else "Partly ready" if score >= 50 else "Needs work")

a, b, c, d = st.columns(4)
a.metric("Match score", f"{score}%", border=True)
b.metric("Skills matched", len(r["matched"]), border=True)
c.metric("Skills missing", len(r["missing"]), border=True)
d.metric("Verdict", verdict, border=True)
st.progress(score / 100)

left, right = st.columns(2)
left.success("**You have**\n\n" + (", ".join(r["matched"]) or "None found"))
right.error("**To learn**\n\n" + (", ".join(r["missing"]) or "Nothing missing"))

plan_tab, company_tab = st.tabs(["📝 Report and study plan", "🏢 Company facts"])
with plan_tab:
    st.markdown(r["report"].split("### Company notes:")[0])
with company_tab:
    st.subheader(r["company"])
    for text, url in r.get("verified", []):
        with st.container(border=True):
            st.markdown(f"{text}\n\n[Open source]({url})")
    if not r.get("verified"):
        st.write("No verified facts found. Try running it again.")

st.download_button("⬇️ Download report", r["report"], "readiness_report.md")
