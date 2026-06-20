import streamlit as st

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

st.title("How to avoid cancer")

st.info("""
While there is no way to guarantee you will not get cancer in your lifetime, there are ways to decrease the risk.

-**Do not use tobacco.** Extensive study and research has found smoking to be heavily linked to many kinds of cancer, and chewing tobacco has been linked to types of cancer too. Even being around smokers frequently increases your risk of cancer. 

-**Eat healthier.** Eating a healthier diet(particularly fruits and vegetables) has been linked to lower rates of cancer
Stay at a healthy weight.** Staying at a healthy weight has been shown to help decrease the risk of breast, colon, kidney and pancreas and liver cancer.

-**Protect yourself from the sun.** Skin cancer is one of the most common types of cancer, and exposure to the sun is a large cause of skin cancer

""")