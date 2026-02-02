import streamlit as st

# ---------- PAGE CONFIG ----------
st.set_page_config(
    page_title="Kgothatso Matlala | Mathematics Researcher",
    page_icon="📐",
    layout="wide"
)

# ---------- CUSTOM CSS ----------
st.markdown("""
<style>
/* Main background */
.main {
    background-color: #f9f9fb;
}

/* Headers */
h1, h2, h3 {
    color: #1f2a44;
    font-family: 'Georgia', serif;
}

/* Paragraph text */
p, li {
    font-size: 17px;
    line-height: 1.7;
}

/* Sidebar styling */
[data-testid="stSidebar"] {
    background-color: #1f2a44;
    color: white;
}

[data-testid="stSidebar"] h2, 
[data-testid="stSidebar"] p {
    color: white;
}

/* Divider */
hr {
    border: 1px solid #ddd;
}
</style>
""", unsafe_allow_html=True)

# ---------- SIDEBAR ----------
st.sidebar.title("📐 Profile")

st.sidebar.markdown("""
**Kgothatso Matlala**  
Honours Mathematics Student
""")

st.sidebar.divider()

section = st.sidebar.radio(
    "Navigate",
    ["About Me", "Education", "Projects", "Skills", "Contact"]
)

st.sidebar.divider()

st.sidebar.markdown("""
📍 Pretoria, Gauteng  
📞 064 454 3387  
📧 kgothatsomatlala23@gmail.com
""")

st.sidebar.markdown("---")
st.sidebar.markdown("**Research Interests**")
st.sidebar.markdown("""
- Pure Mathematics  
- Applied Mathematics  
- Mathematical Modelling  
- Quantitative Analysis  
""")

# ---------- MAIN PAGE ----------
st.title("Kgothatso Matlala")
st.subheader("BSc Honours in Mathematics")

st.markdown("""
Aspiring **mathematics researcher** with strong analytical skills and a deep interest in 
mathematical theory, logical reasoning, and problem-solving. Currently completing an 
Honours degree in Mathematics and preparing for postgraduate research.
""")

st.divider()

# ---------- CONDITIONAL SECTIONS ----------
if section == "About Me":
    st.header("👩🏽‍🎓 About Me")
    st.markdown("""
    I am an Honours student in **Mathematics**, passionate about understanding complex 
    mathematical structures and developing rigorous analytical solutions to problems.

    My academic background has strengthened my ability to work independently, reason 
    abstractly, and communicate mathematical ideas clearly.
    """)

elif section == "Education":
    st.header("🎓 Education")
    st.markdown("""
    **Bachelor of Science (Honours) in Mathematics**  
    *Currently Enrolled*

    **Key Coursework:**
    - Advanced Calculus  
    - Linear Algebra  
    - Real Analysis  
    - Abstract Algebra  
    - Differential Equations  
    - Mathematical Modelling  
    """)

elif section == "Projects":
    st.header("📊 Academic Projects & Coursework")
    st.markdown("""
    Although I am early in my research journey, I actively engage in academic work such as:

    - Proof-based problem solving  
    - Applied mathematics modelling tasks  
    - Independent study topics  
    - Computational exploration using Python  

    This section will expand as I complete my honours research project.
    """)

elif section == "Skills":
    st.header("🧠 Skills")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
        **Mathematical Skills**
        - Logical reasoning  
        - Proof writing  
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
        """)

elif section == "Contact":
    st.header("📞 Contact Information")
    st.markdown("""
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
