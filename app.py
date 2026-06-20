import streamlit as st


st.set_page_config(
    page_title="Cancer Awareness Website",
    page_icon="🎗️",
    layout="wide"
)

st.markdown("""
<style>
[data-testid="stHeader"] {
    background: linear-gradient(
        90deg,
        #E8EFE5,
        #F5F2EA
    );
}
</style>
""", unsafe_allow_html=True)
st.markdown("""
<style>
.stApp {
    background: linear-gradient(
        135deg,
        #d8f3dc 0%,
        #e8e4d8 100%
    );
}
</style>
""", unsafe_allow_html=True)

st.title("Cancer Awareness Website")

st.info("""
Welcome to my Cancer Awareness Website.

Use the buttons below to explore:
- What is Cancer
- Types of Cancer
- Danger/Effects of Cancer
- Treatments for Cancer
- How to avoid Cancer
- What we can do to raise awareness about Cancer
""")

col1, col2, col3, col4, col5, col6 = st.columns(6)

with col1:
    if st.button("What is Cancer?", type ="primary"):
        st.switch_page("pages/1_What_Is_Cancer.py")

with col2:

    if st.button("Types of Cancer", type ="primary"):
        st.switch_page("pages/2_Types_Of_Cancer.py")

with col3:
    if st.button("Danger/Effects of Cancer", type ="primary"):
        st.switch_page("pages/3_Danger_Effects_Of_Cancer.py")

with col4:

    if st.button("Treatments for Cancer", type ="primary"):
        st.switch_page("pages/4_Treatments_For_Cancer.py")

with col5:
    if st.button("How to avoid Cancer", type ="primary"):
        st.switch_page("pages/5_How_To_Avoid_Cancer.py")

with col6:

    if st.button("What we can do to raise awareness about cancer", type ="primary"):
        st.switch_page("pages/6_Awareness_For_Cancer.py")

with st.sidebar:

    st.title("Sources")

    st.link_button(
        "WHO",
        "https://www.who.int/health-topics/cancer"
    )

    st.link_button(
        "ACS journals",
        "https://acsjournals.onlinelibrary.wiley.com/doi/pdf/10.3322/caac.21871"
    )

    st.link_button(
        "Pfizer",
        "https://www.pfizer.com/disease-and-conditions/cancers"
    )

    st.link_button(
        "Mayoclinic",
        "https://www.mayoclinic.org/tests-procedures/cancer-treatment/about/pac-20393344"
    )