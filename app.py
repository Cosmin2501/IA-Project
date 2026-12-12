import streamlit as st

from interface.fire_page import show_fire_page
from interface.vehicle_page import show_vehicle_page

st.set_page_config(
    page_title="Teoria Dempster-Shafer",
    page_icon="🔎",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>

    .main-title {
        font-size: 38px;
        font-weight: 700;
        color: #17365D;
        margin-bottom: 5px;
    }

    .subtitle {
        font-size: 17px;
        color: #64748b;
        margin-bottom: 25px;
    }

    div[data-testid="stMetric"] {
        background-color: #f4f7fb;
        border: 1px solid #dce5ef;
        padding: 15px;
        border-radius: 10px;
    }

</style>
""", unsafe_allow_html=True)


st.markdown(
    '<div class="main-title">Teoria Dempster-Shafer</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Fuziunea informațiilor provenite de la mai multe surse '
    'pentru luarea deciziilor în condiții de incertitudine.'
    '</div>',
    unsafe_allow_html=True
)

st.sidebar.title("Navigare")

problem = st.sidebar.radio(
    "Alege problema:",
    [
        "Detectarea incendiilor",
        "Vehicul autonom"
    ]
)

st.sidebar.divider()

st.sidebar.markdown("### Despre aplicație")

st.sidebar.write(
    "Aplicația utilizează teoria Dempster-Shafer "
    "pentru combinarea informațiilor provenite de la "
    "mai mulți senzori."
)

st.sidebar.markdown("""
**Funcționalități:**

- Selectarea scenariilor;
- Analiza informațiilor senzorilor;
- Combinarea funcțiilor de masă;
- Calcularea conflictului;
- Calcularea Belief și Plausibility;
- Reprezentarea grafică a rezultatelor.
""")

if problem == "Detectarea incendiilor":

    show_fire_page()

elif problem == "Vehicul autonom":

    show_vehicle_page()
