FRAME = frozenset({"Flacără", "Mocnire", "Abur/Praf", "Normal"})


def make_mass(values):
    """
    Construieste o functie de masa.

    Fiecare element contine:
    - o multime de ipoteze;
    - masa atribuita acelei multimi.
    """

    return {frozenset(hypotheses): value for hypotheses, value in values}


def get_scenarios():

    scenarios = {
        # 1. INCENDIU REAL
        "Incendiu real": {
            "description": (
                "Exista un incendiu cu flacara vizibila. "
                "Detectorul de fum, senzorul CO, senzorul "
                "de temperatura si camera furnizeaza indicii "
                "care sustin existenta incendiului."
            ),
            "masses": {
                "Detector de fum": make_mass(
                    [
                        ({"Flacără", "Mocnire"}, 0.75),
                        ({"Abur/Praf"}, 0.10),
                        (FRAME, 0.15),
                    ]
                ),
                "Senzor CO": make_mass(
                    [({"Flacără", "Mocnire"}, 0.80), ({"Normal"}, 0.05), (FRAME, 0.15)]
                ),
                "Senzor temperatură": make_mass(
                    [({"Flacără", "Mocnire"}, 0.85), ({"Normal"}, 0.05), (FRAME, 0.10)]
                ),
                "Cameră": make_mass(
                    [({"Flacără"}, 0.90), ({"Normal"}, 0.05), (FRAME, 0.05)]
                ),
            },
        },
        # 2. ALARMA FALSA - ABUR
        "Alarmă falsă - abur": {
            "description": (
                "Detectorul de fum semnaleaza o posibila "
                "problema din cauza aburului, de exemplu "
                "in apropierea unei bai. Ceilalti senzori "
                "nu confirma existenta unui incendiu."
            ),
            "masses": {
                "Detector de fum": make_mass(
                    [
                        ({"Flacără", "Mocnire", "Abur/Praf"}, 0.75),
                        ({"Normal"}, 0.05),
                        (FRAME, 0.20),
                    ]
                ),
                "Senzor CO": make_mass(
                    [({"Normal"}, 0.80), ({"Flacără", "Mocnire"}, 0.05), (FRAME, 0.15)]
                ),
                "Senzor temperatură": make_mass(
                    [({"Normal"}, 0.85), ({"Flacără", "Mocnire"}, 0.05), (FRAME, 0.10)]
                ),
                "Cameră": make_mass(
                    [({"Normal"}, 0.85), ({"Flacără"}, 0.05), (FRAME, 0.10)]
                ),
            },
        },
        # 3. INCENDIU CU MOClNIRE
        "Incendiu cu mocnire": {
            "description": (
                "Exista un incendiu fara flacara vizibila. "
                "Fumul, concentratia de CO si temperatura "
                "sustin ipoteza de mocnire. Camera nu "
                "detecteaza o flacara vizibila."
            ),
            "masses": {
                "Detector de fum": make_mass(
                    [
                        ({"Flacără", "Mocnire"}, 0.85),
                        ({"Abur/Praf"}, 0.05),
                        (FRAME, 0.10),
                    ]
                ),
                "Senzor CO": make_mass(
                    [({"Mocnire"}, 0.70), ({"Flacără"}, 0.10), (FRAME, 0.20)]
                ),
                "Senzor temperatură": make_mass(
                    [({"Mocnire", "Flacără"}, 0.80), ({"Normal"}, 0.05), (FRAME, 0.15)]
                ),
                "Cameră": make_mass(
                    [({"Normal"}, 0.50), ({"Mocnire", "Flacără"}, 0.10), (FRAME, 0.40)]
                ),
            },
        },
        # 4. FUM DENS FARA FLACARA VIZIBILA
        "Fum dens fără flacără vizibilă": {
            "description": (
                "In incapere exista fum dens, dar nu sunt "
                "vizibile flacari. Detectorul de fum si "
                "senzorul CO indica un proces de ardere. "
                "Camera nu poate identifica flacari, iar "
                "temperatura este moderat crescuta."
            ),
            "masses": {
                "Detector de fum": make_mass(
                    [
                        ({"Flacără", "Mocnire"}, 0.90),
                        ({"Abur/Praf"}, 0.03),
                        (FRAME, 0.07),
                    ]
                ),
                "Senzor CO": make_mass(
                    [({"Mocnire"}, 0.80), ({"Flacără"}, 0.05), (FRAME, 0.15)]
                ),
                "Senzor temperatură": make_mass(
                    [({"Mocnire", "Flacără"}, 0.65), ({"Normal"}, 0.10), (FRAME, 0.25)]
                ),
                "Cameră": make_mass(
                    [
                        ({"Mocnire", "Abur/Praf"}, 0.55),
                        ({"Normal"}, 0.15),
                        (FRAME, 0.30),
                    ]
                ),
            },
        },
        # 5. ABUR DENS IN BUCATARIE
        "Abur dens în bucătărie": {
            "description": (
                "In bucatarie se formeaza o cantitate mare "
                "de abur in timpul gatitului. Detectorul "
                "de fum este declansat, dar senzorul CO "
                "si camera nu identifica indicii clare "
                "ale unui incendiu."
            ),
            "masses": {
                "Detector de fum": make_mass(
                    [({"Flacără", "Mocnire", "Abur/Praf"}, 0.85), (FRAME, 0.15)]
                ),
                "Senzor CO": make_mass(
                    [
                        ({"Abur/Praf", "Normal"}, 0.90),
                        ({"Mocnire"}, 0.02),
                        (FRAME, 0.08),
                    ]
                ),
                "Senzor temperatură": make_mass(
                    [
                        ({"Normal", "Abur/Praf"}, 0.70),
                        ({"Abur/Praf"}, 0.20),
                        (FRAME, 0.10),
                    ]
                ),
                "Cameră": make_mass(
                    [({"Abur/Praf"}, 0.80), ({"Normal"}, 0.10), (FRAME, 0.10)]
                ),
            },
        },
        # 6. DETECTOR DE FUM DEFECT
        "Detector de fum defect": {
            "description": (
                "Detectorul de fum este defect si furnizeaza "
                "informatii nesigure. Senzorul CO detecteaza "
                "gaze de ardere, temperatura este ridicata, "
                "iar camera identifica flacari."
            ),
            "masses": {
                "Detector de fum": make_mass(
                    [(FRAME, 0.80), ({"Abur/Praf"}, 0.10), ({"Normal"}, 0.10)]
                ),
                "Senzor CO": make_mass(
                    [({"Flacără", "Mocnire"}, 0.80), ({"Normal"}, 0.05), (FRAME, 0.15)]
                ),
                "Senzor temperatură": make_mass(
                    [({"Flacără"}, 0.75), ({"Mocnire"}, 0.10), (FRAME, 0.15)]
                ),
                "Cameră": make_mass(
                    [({"Flacără"}, 0.90), ({"Normal"}, 0.02), (FRAME, 0.08)]
                ),
            },
        },
        # 7. INCENDIU ELECTRIC INCIPIENT
        "Incendiu electric incipient": {
            "description": (
                "Un defect electric provoaca incalzirea "
                "unui cablu si aparitia unor scantei. "
                "Fumul este redus, concentratia de CO "
                "este inca scazuta, iar camera identifica "
                "semne vizuale ale unui posibil incendiu."
            ),
            "masses": {
                "Detector de fum": make_mass(
                    [
                        ({"Flacără", "Mocnire"}, 0.50),
                        ({"Abur/Praf"}, 0.20),
                        (FRAME, 0.30),
                    ]
                ),
                "Senzor CO": make_mass(
                    [({"Normal"}, 0.55), ({"Mocnire"}, 0.25), (FRAME, 0.20)]
                ),
                "Senzor temperatură": make_mass(
                    [({"Flacără", "Mocnire"}, 0.65), ({"Normal"}, 0.10), (FRAME, 0.25)]
                ),
                "Cameră": make_mass(
                    [({"Flacără"}, 0.75), ({"Normal"}, 0.05), (FRAME, 0.20)]
                ),
            },
        },
        # 8. INCENDIU STINS, DAR FUM PERSISTENT
        "Incendiu stins, fum persistent": {
            "description": (
                "Incendiul a fost stins, dar in incapere "
                "mai exista fum. Detectorul de fum continua "
                "sa semnaleze prezenta acestuia. Senzorul "
                "CO indica valori in scadere, temperatura "
                "revine la normal, iar camera nu mai "
                "identifica flacari."
            ),
            "masses": {
                "Detector de fum": make_mass(
                    [
                        ({"Flacără", "Mocnire", "Abur/Praf"}, 0.65),
                        ({"Normal"}, 0.10),
                        (FRAME, 0.25),
                    ]
                ),
                "Senzor CO": make_mass(
                    [({"Normal"}, 0.65), ({"Mocnire"}, 0.15), (FRAME, 0.20)]
                ),
                "Senzor temperatură": make_mass(
                    [({"Normal"}, 0.85), ({"Mocnire"}, 0.05), (FRAME, 0.10)]
                ),
                "Cameră": make_mass(
                    [({"Normal"}, 0.75), ({"Abur/Praf"}, 0.10), (FRAME, 0.15)]
                ),
            },
        },
        # 9. IMAGINEA UNUI FOC LA TELEVIZOR
        "Flacără la televizor": {
            "description": (
                "La televizor ruleaza imaginea unui semineu "
                "cu foc. Camera detecteaza flacara din imagine, "
                "dar in incapere nu exista fum, concentratia "
                "de CO este normala, iar temperatura este stabila. "
                "Camera intra in conflict cu ceilalti senzori."
            ),
            "masses": {
                "Detector de fum": make_mass([({"Normal"}, 0.80), (FRAME, 0.20)]),
                "Senzor CO": make_mass(
                    [({"Abur/Praf", "Normal"}, 0.85), (FRAME, 0.15)]
                ),
                "Senzor temperatură": make_mass(
                    [({"Mocnire", "Abur/Praf", "Normal"}, 0.85), (FRAME, 0.15)]
                ),
                "Cameră": make_mass([({"Flacără"}, 0.85), (FRAME, 0.15)]),
            },
        },
    }

    return scenarios
