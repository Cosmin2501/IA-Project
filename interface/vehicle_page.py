
import streamlit as st

from autonomous_vehicle.scenarios import FRAME, get_scenarios
from interface.common import (
    display_sensor_masses,
    display_result
)


def show_vehicle_page():

    st.title("Clasificarea obstacolelor – Vehicul autonom")

    st.write(
        "Sistemul combină informațiile provenite de la "
        "cameră, radar și LiDAR pentru clasificarea "
        "obiectelor întâlnite în trafic."
    )

    st.subheader("Cadrul de discernământ")

    st.code(
        "Θ = {Pieton, Biciclist, Mașină, Obiect static}"
    )

    st.info(
        "Fiecare senzor furnizează informații despre "
        "obiectul detectat. Combinarea acestora permite "
        "gestionarea incertitudinii și a contradicțiilor."
    )

    with st.expander("Cum funcționează algoritmul?"):

        st.write(
            "Camera analizează imaginile pentru identificarea "
            "și clasificarea obiectelor."
        )

        st.write(
            "Radarul furnizează informații despre distanța "
            "și viteza obiectelor, iar LiDAR-ul contribuie "
            "la identificarea poziției și formei acestora."
        )

        st.write(
            "Fiecare senzor furnizează o funcție de masă. "
            "Aceste funcții sunt combinate succesiv folosind "
            "regula Dempster-Shafer."
        )

        st.write(
            "Pentru fiecare etapă sunt calculate intersecțiile "
            "ipotezelor, produsele maselor, conflictul dintre "
            "surse și distribuția normalizată."
        )

        st.write(
            "Rezultatul final este analizat folosind "
            "indicatorii Belief și Plausibility."
        )

    scenarios = get_scenarios()

    selected_scenario = st.selectbox(
        "Selectează scenariul:",
        list(scenarios.keys()),
        key="vehicle_scenario"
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
        "vehicle_result",
        selected_scenario
    )
