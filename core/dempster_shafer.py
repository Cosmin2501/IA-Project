
import math


EPSILON = 1e-12


def validate_mass(mass, frame):
    """
    Verifica daca o functie de masa respecta regulile
    teoriei Dempster-Shafer.
    """

    if not isinstance(mass, dict) or not mass:
        raise ValueError(
            "Functia de masa trebuie sa fie un dictionar nevid."
        )

    total = 0.0

    for hypothesis, value in mass.items():

        if not isinstance(hypothesis, frozenset):
            raise ValueError(
                "Fiecare ipoteza trebuie reprezentata prin frozenset."
            )

        if not hypothesis:
            raise ValueError(
                "Masa multimii vide trebuie sa fie 0 si nu se include."
            )

        if not hypothesis.issubset(frame):
            raise ValueError(
                f"Ipoteza {hypothesis} nu apartine cadrului de discernamant."
            )

        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise ValueError(
                "Masele trebuie sa fie valori numerice."
            )

        if not math.isfinite(value) or value < 0:
            raise ValueError(
                "Masele trebuie sa fie finite si nenegative."
            )

        total += value

    if not math.isclose(
        total, 1.0, rel_tol=1e-9, abs_tol=1e-9
    ):
        raise ValueError(
            f"Suma maselor trebuie sa fie 1. Suma actuala este {total}."
        )


def combine_two_masses(m1, m2, frame):
    """
    Combina doua functii de masa folosind regula Dempster.

    Returneaza:
    - functia de masa rezultata;
    - conflictul K;
    - detaliile tuturor intersectiilor;
    - masele cumulate inainte de normalizare;
    - masele normalizate.
    """

    validate_mass(m1, frame)
    validate_mass(m2, frame)

    combined = {}
    conflict = 0.0

    intersections = []

    for hypothesis1, mass1 in m1.items():

        for hypothesis2, mass2 in m2.items():

            intersection = hypothesis1.intersection(hypothesis2)

            product = mass1 * mass2

            intersections.append({
                "hypothesis1": hypothesis1,
                "hypothesis2": hypothesis2,
                "intersection": intersection,
                "mass1": mass1,
                "mass2": mass2,
                "product": product,
                "is_conflict": not intersection
            })

            if not intersection:

                conflict += product

            else:

                combined[intersection] = (
                    combined.get(intersection, 0.0) + product
                )

    denominator = 1.0 - conflict

    if denominator <= EPSILON:
        raise ValueError(
            "Conflict total intre surse. "
            "Regula Dempster nu poate fi normalizata."
        )

    # Normalizarea maselor.
    normalized = {
        hypothesis: value / denominator
        for hypothesis, value in combined.items()
    }

    details = {
        "intersections": intersections,
        "conflict": conflict,
        "denominator": denominator,
        "raw_combined": combined.copy(),
        "normalized": normalized.copy()
    }

    return normalized, conflict, details


def combine_multiple_masses(masses, frame, source_names=None):
    """
    Combina succesiv mai multe functii de masa.

    Returneaza:
    - functia de masa finala;
    - lista conflictelor;
    - detaliile fiecarei etape de combinare.
    """

    if not masses:
        raise ValueError(
            "Nu exista functii de masa de combinat."
        )

    for mass in masses:
        validate_mass(mass, frame)

    if source_names is None:
        source_names = [
            f"Sursa {i + 1}"
            for i in range(len(masses))
        ]

    if len(source_names) != len(masses):
        raise ValueError(
            "Numarul denumirilor trebuie sa corespunda "
            "numarului functiilor de masa."
        )

    combined = masses[0].copy()

    conflicts = []
    steps = []

    current_source = source_names[0]

    for index, mass in enumerate(masses[1:], start=1):

        next_source = source_names[index]

        result, conflict, details = combine_two_masses(
            combined,
            mass,
            frame
        )

        conflicts.append(conflict)

        steps.append({
            "source1": current_source,
            "source2": next_source,
            "intersections": details["intersections"],
            "conflict": details["conflict"],
            "denominator": details["denominator"],
            "raw_combined": details["raw_combined"],
            "normalized": details["normalized"]
        })

        combined = result

        current_source = (
            f"Rezultat ({current_source} + {next_source})"
        )

    return combined, conflicts, steps


def calculate_belief(mass, hypothesis):
    """
    Calculeaza Belief pentru o ipoteza A.

    Bel(A) = suma maselor tuturor submultimilor
    care sunt incluse in A.
    """

    result = 0.0

    for subset, value in mass.items():

        if subset.issubset(hypothesis):
            result += value

    return result


def calculate_plausibility(mass, hypothesis, frame):
    """
    Calculeaza Plausibility pentru o ipoteza A.

    Pl(A) = 1 - Bel(complementul lui A).
    """

    complement = frame.difference(hypothesis)

    return 1.0 - calculate_belief(
        mass,
        complement
    )


def calculate_intervals(mass, frame):
    """
    Calculeaza Belief si Plausibility pentru
    fiecare ipoteza individuala din cadrul Theta.
    """

    results = {}

    for hypothesis in frame:

        singleton = frozenset({hypothesis})

        belief = calculate_belief(
            mass,
            singleton
        )

        plausibility = calculate_plausibility(
            mass,
            singleton,
            frame
        )

        results[hypothesis] = {
            "belief": belief,
            "plausibility": plausibility
        }

    return results
