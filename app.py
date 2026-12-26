import streamlit as st
from pypdf import PdfReader
from agents import app as graph

st.title("PlacementPilot")
st.caption("Multi-agent placement readiness checker")

file = st.file_uploader("Upload your resume (PDF)", type="pdf")
company = st.text_input("Company name")
jd = st.text_area("Job description", height=180)

if st.button("Check my readiness"):
    if not (file and company.strip() and jd.strip()):
        st.warning("Please add a resume, company and job description.")
        st.stop()
    resume = "\n".join(p.extract_text() or "" for p in PdfReader(file).pages)
    if not resume.strip():
        st.error("No text found. Use a text PDF, not a scanned image.")
        st.stop()

    inputs = {"question": "Am I ready for this role?", "jd": jd,
              "company": company, "resume": resume}
    report = ""
    try:
        with st.status("Agents working...", expanded=True) as status:
            for step in graph.stream(inputs, stream_mode="updates"):
                for agent, data in step.items():
                    st.write(f"✅ {agent} finished")
                    if agent == "writer":
                        report = data["report"]
            status.update(label="Done", state="complete")
    except Exception as e:
        st.error(f"Something went wrong: {e}")
        st.stop()

    st.markdown(report.replace("\n", "  \n"))
    st.download_button("Download report", report, "report.txt")
