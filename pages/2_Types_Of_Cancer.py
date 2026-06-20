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

st.title("Types of Cancer")

data = {
    "**Types of Cancer**": ["Gential system", "Digestive System", "Breast Cancer", "Respiratory", "Urinary", "Skin", "Lymphoma", "Leukemia", "Oral", "Endocrine", "Other", "Myeloma", "Nervous System", "Soft Tissue", "Bones/Joint", "Eye Cancer"],
    "**% of Cancer Cases**": ["37.92", "17.74", "15.66", "12.03", "8.35", "5.52", "4.36", "3.28", "2.92", "2.55", "1.83", "1.77", "1.22", "0.66", "0.18", "0.15"],
    "**% of Cancer-caused deaths**": ["17.53", "28.23", "6.91", "21.06", "5.36", "2.28", "3.32", "2.81", "2.07", "0.56", "8.61", "1.95", "2.97", "0.88", "0.35", "0.88"],
}

st.table(data)

st.info("""
**Gential cancer:** Cancers affecting the reproductive organs, including the prostate, testes, and penis in males, and the uterus, ovaries, cervix, vulva, and vagina in females 

**Digestive system:** Cancers that develop in the stomach and nearby organs. 

**Breast:** Cancers that form in the tissues of the breast, which occur most commonly in females but could also occur in males. 

**Respiratory system:** Cancers affecting the organs involved in breathing, primarily the lungs, bronchus, and larynx (voice box). 

**Urinary system:** Cancers that develop in organs whose functions are to remove waste from the body

**Skin cancer:** Cancers that develop in skin cells, most notably melanoma

**Lymphoma:** Cancer originating in the lymphatic system(a major part of the body’s immune system)

**Leukemia:** Cancer in the body’s blood-forming organs such as bone marrow

**Oral cavity & pharynx:** Cancers affecting the mouth, throat and organs inside them

**Endocrine system:** Cancers affecting the glands in which the body produces hormones

**Myeloma:** Cancer that forms in white blood cells int he body that aid the immune system

**Nervous system cancer:** Cancers that originate in the central nervous system, including the brain and spinal cord 

**Soft tissue:** Cancers that develop in soft tissue int he body such as heart, nerves, brain, etc
Bone and joint: Cancers that form directly inside the skeleton, affecting bones and cartilage

**Eye cancer:** Cancers affecting the tissues of the eye

""")

