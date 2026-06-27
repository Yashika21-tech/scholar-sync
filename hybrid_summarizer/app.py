import streamlit as st

from main import (
    get_papers,
    generate_all_output
)

# PAGE CONFIG

st.set_page_config(
    page_title="Smart Research Assistant",
    page_icon="📚",
    layout="centered"
)

# UI


st.markdown("""
<style>

.block-container{
    max-width:850px;
    padding-top:2rem;
}

.stButton > button{
    width:100%;
    border-radius:10px;
    border:none;
    background:#5B4BFF;
    color:white;
    font-weight:600;
}

.paper-card{
    padding:15px;
    border:1px solid #e5e5e5;
    border-radius:12px;
    margin-bottom:10px;
    background:white;
}

.section{
    padding:18px;
    border-radius:12px;
    border:1px solid #ececec;
    background:#fafafa;
    margin-bottom:16px;
}

.hook{
    background:linear-gradient(135deg,#5B4BFF,#7B6DFF);
    color:white;
    padding:20px;
    border-radius:14px;
    margin-bottom:18px;
}

</style>
""", unsafe_allow_html=True)

# HEADER

st.title("📚 Smart Research Assistant")

st.caption(
    "Explore research papers with AI-generated summaries and insights."
)

# INPUTS

query = st.text_input(
    "Search Research Topic",
    placeholder="Enter topic..."
)

col1, col2 = st.columns(2)

with col1:

    mode = st.selectbox(
        "Summary Length",
        ["short", "medium", "long"],
        index=1
    )

with col2:

    audience = st.selectbox(
        "Audience",
        ["Student", "Teacher"]
    )

search = st.button("Search Papers")

# SESSION STATE

if "papers" not in st.session_state:
    st.session_state.papers = []

if "selected_paper" not in st.session_state:
    st.session_state.selected_paper = None

# FETCH PAPERS

if search and query:

    with st.spinner("Fetching papers..."):

        st.session_state.papers = get_papers(query)

# PAPER LIST


if st.session_state.papers:

    st.subheader("📄 Research Papers")

    for idx, paper in enumerate(
        st.session_state.papers
    ):

        st.markdown(f"""
        <div class="paper-card">
            <b>{paper['title']}</b>
        </div>
        """, unsafe_allow_html=True)

        if st.button(
            "Open Paper",
            key=f"paper_{idx}"
        ):

            st.session_state.selected_paper = paper

# OUTPUT

if st.session_state.selected_paper:

    paper = st.session_state.selected_paper

    st.divider()

    st.header(paper["title"])

    with st.spinner(
        "Generating AI insights..."
    ):

        out = generate_all_output(
            paper=paper,
            mode=mode,
            audience=audience
        )

    # STUDENT HOOK

    if audience == "Student":

        st.markdown(f"""
        <div class="hook">
            <h4>🔥 Why This Is Interesting</h4>
            <p>{out["hook"]}</p>
        </div>
        """, unsafe_allow_html=True)

    # SUMMARY

    st.markdown(
        '<div class="section">',
        unsafe_allow_html=True
    )

    st.subheader("📄 Summary")

    st.write(out["summary"])

    st.markdown(
        "</div>",
        unsafe_allow_html=True
    )

    # QUICK EXPLAIN

    if audience == "Student":

        st.markdown(
            '<div class="section">',
            unsafe_allow_html=True
        )

        st.subheader(
            "⚡ Explain in 10 Seconds"
        )

        st.write(out["quick"])

        st.markdown(
            "</div>",
            unsafe_allow_html=True
        )

    # INSIGHTS

    st.markdown(
        '<div class="section">',
        unsafe_allow_html=True
    )

    st.subheader("🔑 Key Insights")

    for insight in out["insights"]:

        st.markdown(
            f"- {insight}"
        )

    st.markdown(
        "</div>",
        unsafe_allow_html=True
    )

    # EXAMPLE

    st.markdown(
        '<div class="section">',
        unsafe_allow_html=True
    )

    st.subheader(
        "🌍 Real World Example"
    )

    st.write(out["example"])

    st.markdown(
        "</div>",
        unsafe_allow_html=True
    )

    # ANALOGY

    if audience == "Student":

        st.markdown(
            '<div class="section">',
            unsafe_allow_html=True
        )

        st.subheader(
            "🧠 Simple Analogy"
        )

        st.write(out["meme"])

        st.markdown(
            "</div>",
            unsafe_allow_html=True
        )

    # QUESTIONS

    st.markdown(
        '<div class="section">',
        unsafe_allow_html=True
    )

    st.subheader(
        "❓ Think About This"
    )

    for q in out["questions"]:

        st.markdown(
            f"- {q}"
        )

    st.markdown(
        "</div>",
        unsafe_allow_html=True
    )

    # SOURCE SENTENCES

    with st.expander(
        "Why this summary was selected"
    ):

        for sent, score in out[
            "top_sentences"
        ]:

            st.write(sent)

            st.caption(
                f"Score: {score:.2f}"
            )
