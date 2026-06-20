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

st.title("Cancer Treatments:")

st.info("""
Cancer treatments involve attempts to shrink or slow down your cancer so that you may live a longer lifespan, although it is currently not possible to consistently kill the cancer through treatment.

Treatment methods include:

**Surgery:** The goal of this type of treatment is to try and remove the cancer or however much is possible

**Chemotherapy:** Strong medicines that attempt to kill cancer cells

**Radiation therapy:** Strong radiation is placed inside or projected onto the body in an attempt to kill cancer cells

**Bone marrow/stem cell transplant:** Healthy bone marrow stem cells are placed in the body to try and heal cells damaged by other therapy methods

**Immunotherapy:** Involves medicines that help the body’s immune system to try and find the cancers cells and then eradicate them.

**Hormone therapy:** Removes hormones that many help cancers grow.

**Targeted therapy:** Medicines that target chemicals in cancer cells, causing them to die

**Cryoblation:** a treatment that tries to kill cancer with cold

**Radiofrequency ablation:** Electrical energy heats cancer cels, causing them to die

None of these treatments are a guaranteed consistent way to beat cancer, and almost all of these have side effects as a trade-off for success rate.

""")