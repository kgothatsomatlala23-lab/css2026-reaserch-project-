import streamlit as st

# ---------- PAGE CONFIG ----------
st.set_page_config(
    page_title="Kgothatso Matlala | Mathematics Researcher",
    page_icon="📐",
    layout="wide"
)

# ---------- HEADER ----------
st.title("📐 Kgothatso Matlala")
st.subheader("BSc Honours in Mathematics")

st.markdown("""
**Aspiring mathematician and researcher** with a strong interest in mathematical theory, 
problem-solving, and analytical thinking. Currently completing my Honours in Mathematics 
and building a foundation for postgraduate research.
""")

st.divider()

# ---------- ABOUT ME ----------
st.header("👩🏽‍🎓 About Me")

st.markdown("""
I am an Honours student in **Mathematics**, passionate about understanding complex systems,
logical structures, and abstract reasoning. My academic journey has equipped me with
strong problem-solving skills, mathematical rigor, and the ability to think analytically.

I am interested in pursuing **research-oriented opportunities** and further postgraduate
studies in mathematics or related quantitative fields.
""")

# ---------- EDUCATION ----------
st.header("🎓 Education")

st.markdown("""
**Bachelor of Science (Honours) in Mathematics**  
*Currently enrolled*

Relevant coursework may include:
- Advanced Calculus
- Linear Algebra
- Real Analysis
- Abstract Algebra
- Differential Equations
- Mathematical Modelling
""")

# ---------- PROJECTS ----------
st.header("📊 Academic Projects & Coursework")

st.markdown("""
Since I am early in my research career, I showcase selected academic work and projects:

- Mathematical problem-solving assignments and proofs  
- Modelling problems from applied mathematics  
- Independent study topics explored during honours  
- Computational mathematics (Python-based exploration)

*(This section will grow as I complete my honours research project.)*
""")

# ---------- SKILLS ----------
st.header("🧠 Skills")

col1, col2 = st.columns(2)

with col1:
    st.markdown("""
**Mathematics Skills**
- Mathematical reasoning
- Proof writing
- Problem solving
- Abstract thinking
- Quantitative analysis
""")

with col2:
    st.markdown("""
**Technical Skills**
- Python
- Streamlit
- LaTeX
- Mathematical computing
- Data analysis (basic)
""")

# ---------- CONTACT ----------
st.header("📞 Contact Information")

st.markdown(f"""
📍 **Address:** The Orchards Ext 31, Pretoria, Gauteng  
📞 **Phone:** 064 454 3387  
📧 **Email:** kgothatsomatlala23@gmail.com
""")

st.divider()

# ---------- FOOTER ----------
st.markdown(
    "<center>© 2026 Kgothatso Matlala | Mathematics Honours Researcher</center>",
    unsafe_allow_html=True
)
