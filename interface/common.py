import pandas as pd
import plotly.express as px
import streamlit as st

from core.dempster_shafer import (
    combine_multiple_masses,
    calculate_intervals
)

def format_hypothesis(hypothesis, frame):

    if hypothesis == frame:
        return "Θ"

    if not hypothesis:
        return "∅ (mulțimea vidă)"

    return "{" + ", ".join(sorted(hypothesis)) + "}"

def mass_to_dataframe(mass, frame):

    rows = []

    for hypothesis, value in mass.items():

        rows.append({
            "Ipoteza": format_hypothesis(hypothesis, frame),
            "Masa": value
        })

    return pd.DataFrame(rows)

def display_sensor_masses(masses, frame):

    st.subheader("1. Informațiile furnizate de senzori")

    for sensor_name, mass in masses.items():

        with st.expander(sensor_name, expanded=True):

            df = mass_to_dataframe(mass, frame)

            st.dataframe(
                df,
                use_container_width=True,
                hide_index=True
            )

def display_intersection_details(step, frame, step_number):

    """
    Afiseaza toate intersectiile dintre doua functii de masa,
    produsele maselor si contributiile la conflict.
    """

    st.subheader(
        f"Etapa {step_number}: {step['source1']} + {step['source2']}"
    )

    intersections = step["intersections"]

    rows = []

    for item in intersections:

        rows.append({
            "Ipoteza sursei 1": format_hypothesis(
                item["hypothesis1"], frame
            ),
            "Masa 1": item["mass1"],
            "Ipoteza sursei 2": format_hypothesis(
                item["hypothesis2"], frame
            ),
            "Masa 2": item["mass2"],
            "Intersecție": format_hypothesis(
                item["intersection"], frame
            ),
            "Produs": item["product"],
            "Conflict": "Da" if item["is_conflict"] else "Nu"
        })

    intersection_df = pd.DataFrame(rows)

    st.markdown("**Tabelul intersecțiilor**")

    st.dataframe(
        intersection_df,
        use_container_width=True,
        hide_index=True
    )

    # Calculul conflictului
    conflict_rows = [
        item for item in intersections
        if item["is_conflict"]
    ]

    conflict_contributions = sum(
        item["product"] for item in conflict_rows
    )

    st.markdown("**Calculul conflictului**")

    st.write(
        "Conflictul K reprezintă suma produselor "
        "corespunzătoare intersecțiilor vide."
    )

    st.latex(
        r"K = \sum_{A \cap B = \emptyset} m_1(A) \cdot m_2(B)"
    )

    if conflict_rows:

        conflict_df = pd.DataFrame([
            {
                "Ipoteza sursei 1": format_hypothesis(
                    item["hypothesis1"], frame
                ),
                "Ipoteza sursei 2": format_hypothesis(
                    item["hypothesis2"], frame
                ),
                "Produs": item["product"]
            }
            for item in conflict_rows
        ])

        st.dataframe(
            conflict_df,
            use_container_width=True,
            hide_index=True
        )

    else:

        st.info("Nu există intersecții vide în această etapă.")

    st.metric(
        label="Conflict K",
        value=f"{step['conflict']:.6f}"
    )

    st.caption(
        f"Suma contribuțiilor la conflict: "
        f"{conflict_contributions:.6f}"
    )

    # Masele cumulate inainte de normalizare
    st.markdown("**Masele cumulate înainte de normalizare**")

    raw_df = mass_to_dataframe(
        step["raw_combined"],
        frame
    )

    st.dataframe(
        raw_df,
        use_container_width=True,
        hide_index=True
    )

    # Normalizarea
    st.markdown("**Normalizarea maselor**")

    st.latex(
        r"m(A) = \frac{\sum_{B \cap C = A} "
        r"m_1(B) \cdot m_2(C)}{1-K}"
    )

    st.write(
        f"Numitorul normalizării: "
        f"1 - K = 1 - {step['conflict']:.6f} "
        f"= {step['denominator']:.6f}"
    )

    normalized_df = mass_to_dataframe(
        step["normalized"],
        frame
    )

    st.markdown("**Masele după normalizare**")

    st.dataframe(
        normalized_df,
        use_container_width=True,
        hide_index=True
    )

def display_result(masses, frame, result_key, selected_scenario):

    st.subheader("2. Combinarea informațiilor")

    if st.button(
        "Execută algoritmul Dempster-Shafer",
        type="primary",
        use_container_width=True,
        key=f"button_{result_key}"
    ):

        try:

            sensor_masses = list(masses.values())

            source_names = list(masses.keys())

            final_mass, conflicts, steps = combine_multiple_masses(
                sensor_masses,
                frame,
                source_names
            )

            st.session_state[result_key] = {
                "scenario": selected_scenario,
                "mass": final_mass,
                "conflicts": conflicts,
                "steps": steps
            }

        except ValueError as error:

            st.error(f"Eroare: {error}")

            st.session_state.pop(result_key, None)

    result = st.session_state.get(result_key)

    if result is None or result["scenario"] != selected_scenario:
        return

    final_mass = result["mass"]
    conflicts = result["conflicts"]
    steps = result["steps"]

    st.divider()

    # Detaliile fiecarei etape de combinare.
    st.subheader("3. Calculul detaliat al intersecțiilor")

    st.write(
        "În această secțiune sunt prezentate toate perechile "
        "de ipoteze, intersecțiile acestora și produsele maselor."
    )

    for index, step in enumerate(steps, start=1):

        with st.expander(
            f"Etapa {index}: {step['source1']} + {step['source2']}",
            expanded=(index == 1)
        ):

            display_intersection_details(
                step,
                frame,
                index
            )

    # Rezultatul final
    st.divider()

    st.subheader("4. Rezultatul combinării")

    result_df = mass_to_dataframe(final_mass, frame)

    st.dataframe(
        result_df,
        use_container_width=True,
        hide_index=True
    )

    # Graficul maselor finale
    chart = px.bar(
        result_df,
        x="Ipoteza",
        y="Masa",
        title="Distribuția finală a maselor",
        range_y=[0, 1]
    )

    chart.update_layout(
        xaxis_title="Ipoteză",
        yaxis_title="Masă"
    )

    st.plotly_chart(
        chart,
        use_container_width=True
    )

    # Conflictul
    st.subheader("5. Conflictul dintre surse")

    if not conflicts:

        st.write(
            "Nu există suficiente surse pentru combinare."
        )

    for index, conflict in enumerate(conflicts):

        source1 = steps[index]["source1"]
        source2 = steps[index]["source2"]

        st.metric(
            label=f"{source1} + {source2}",
            value=f"{conflict:.4f}"
        )

    if conflicts and max(conflicts) > 0.5:

        st.warning(
            "Conflict ridicat între sursele de informații. "
            "Rezultatul trebuie interpretat cu prudență."
        )

    if conflicts:

        conflict_df = pd.DataFrame({
            "Etapa": [
                f"Etapa {index + 1}"
                for index in range(len(conflicts))
            ],
            "Conflict": conflicts
        })

        conflict_chart = px.bar(
            conflict_df,
            x="Etapa",
            y="Conflict",
            title="Evoluția conflictului între etapele de combinare",
            range_y=[0, 1]
        )

        conflict_chart.update_layout(
            xaxis_title="Etapă",
            yaxis_title="Conflict K"
        )

        st.plotly_chart(
            conflict_chart,
            use_container_width=True
        )

    st.caption(
        "Valorile K sunt conflictele calculate la fiecare etapă "
        "de combinare. Ele nu trebuie adunate pentru a obține "
        "un conflict total."
    )

    # Belief si Plausibility
    st.divider()

    st.subheader("6. Belief și Plausibility")

    intervals = calculate_intervals(
        final_mass,
        frame
    )

    rows = []

    for hypothesis, values in intervals.items():

        rows.append({
            "Ipoteză": hypothesis,
            "Belief": values["belief"],
            "Plausibility": values["plausibility"]
        })

    belief_df = pd.DataFrame(rows)

    st.dataframe(
        belief_df,
        use_container_width=True,
        hide_index=True
    )

    # Grafic pentru intervalele Belief - Plausibility
    interval_df = belief_df.melt(
        id_vars="Ipoteză",
        value_vars=["Belief", "Plausibility"],
        var_name="Indicator",
        value_name="Valoare"
    )

    interval_chart = px.bar(
        interval_df,
        x="Ipoteză",
        y="Valoare",
        color="Indicator",
        barmode="group",
        range_y=[0, 1],
        title="Belief și Plausibility pentru fiecare ipoteză"
    )

    interval_chart.update_layout(
        xaxis_title="Ipoteză",
        yaxis_title="Valoare"
    )

    st.plotly_chart(
        interval_chart,
        use_container_width=True
    )

    st.caption(
        "Belief reprezintă susținerea minimă pentru o ipoteză, "
        "iar Plausibility reprezintă limita superioară a "
        "susținerii posibile."
    )

    # Interpretarea rezultatului
    st.subheader("7. Interpretarea rezultatului")

    decision = max(
        intervals,
        key=lambda hypothesis: intervals[hypothesis]["belief"]
    )

    belief = intervals[decision]["belief"]
    plausibility = intervals[decision]["plausibility"]

    if belief == 0:

        st.warning(
            "Nicio ipoteză nu are susținere directă. "
            "Informațiile nu sunt suficiente pentru o decizie."
        )

        return

    st.success(f"Decizia finală: *{decision}*")

    column1, column2, column3 = st.columns(3)

    column1.metric("Belief (minim)", f"{belief:.4f}")
    column2.metric("Plausibility (maxim)", f"{plausibility:.4f}")
    column3.metric("Incertitudine (Pl - Bel)", f"{plausibility - belief:.4f}")

    st.write(
        f"Intervalul de încredere pentru ipoteza *{decision}* este "
        f"*[{belief:.4f}, {plausibility:.4f}]*."
    )

    st.write(
        f"Informațiile de la senzori susțin sigur ipoteza *{decision}* "
        f"în proporție de cel puțin {belief:.2%}, iar cel mult "
        f"{plausibility:.2%} dintre informații sunt compatibile cu ea."
    )

    st.caption(
        "Decizia este ipoteza cu cea mai mare valoare Belief. "
        "Cu cât intervalul este mai îngust, cu atât decizia este mai sigură."
    )