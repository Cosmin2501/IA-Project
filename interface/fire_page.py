
import streamlit as st

from fire_detection.scenarios import FRAME, get_scenarios
from interface.common import (
    display_sensor_masses,
    display_result
)


def show_fire_page():

    st.title("Detectarea incendiilor")

    st.write(
        "Sistemul analizează informațiile provenite de la "
        "detectorul de fum, senzorul de CO, senzorul de "
        "temperatură și cameră."
    )

    st.subheader("Cadrul de discernământ")

    st.code(
        "Θ = {Flacără, Mocnire, Abur/Praf, Normal}"
    )

    st.info(
        "Scopul este identificarea unui posibil incendiu "
        "prin combinarea informațiilor furnizate de senzori."
    )

    with st.expander("Cum funcționează algoritmul?"):

        st.write(
            "Fiecare senzor furnizează o funcție de masă "
            "care exprimă susținerea acordată diferitelor "
            "ipoteze sau grupurilor de ipoteze."
        )

        st.write(
            "Funcțiile de masă sunt combinate succesiv "
            "folosind regula Dempster-Shafer. Pentru fiecare "
            "etapă sunt calculate intersecțiile, conflictul "
            "dintre surse și masele normalizate."
        )

        st.write(
            "La final sunt calculate valorile Belief și "
            "Plausibility pentru fiecare ipoteză individuală."
        )

    scenarios = get_scenarios()

    selected_scenario = st.selectbox(
        "Selectează scenariul:",
        list(scenarios.keys()),
        key="fire_scenario"
    )

    scenario = scenarios[selected_scenario]

    st.subheader("Descrierea scenariului")

    st.write(scenario["description"])

    st.divider()

    masses = scenario["masses"]

    display_sensor_masses(
        masses,
        FRAME
    )

    st.divider()

    display_result(
        masses,
        FRAME,
        "fire_result",
        selected_scenario
    )
