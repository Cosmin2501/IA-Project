FRAME = frozenset({"Pieton", "Biciclist", "Mașină", "Obiect static"})


def make_mass(values):
    """
    Construieste o functie de masa pentru un senzor.
    """
    return {frozenset(hypotheses): value for hypotheses, value in values}


def get_scenarios():

    scenarios = {
        # 1. PIETON DETECTAT CORECT
        "Pieton detectat corect": {
            "description": (
                "Un pieton traverseaza drumul. Camera "
                "identifica forma unui pieton, radarul "
                "detecteaza o tinta cu viteza redusa, "
                "iar LiDAR-ul indica dimensiuni si forma "
                "compatibile cu un pieton."
            ),
            "masses": {
                "Cameră": make_mass(
                    [({"Pieton"}, 0.85), ({"Biciclist"}, 0.05), (FRAME, 0.10)]
                ),
                "Radar": make_mass(
                    [({"Pieton", "Biciclist"}, 0.80), ({"Mașină"}, 0.05), (FRAME, 0.15)]
                ),
                "LiDAR": make_mass(
                    [({"Pieton"}, 0.80), ({"Obiect static"}, 0.05), (FRAME, 0.15)]
                ),
            },
        },
        # 2. VIZIBILITATE REDUSA
        "Vizibilitate redusă": {
            "description": (
                "Conditiile meteo sunt nefavorabile, "
                "iar camera nu poate identifica in mod "
                "fiabil obiectul. Radarul si LiDAR-ul "
                "furnizeaza informatii suplimentare."
            ),
            "masses": {
                "Cameră": make_mass(
                    [(FRAME, 0.85), ({"Pieton"}, 0.10), ({"Mașină"}, 0.05)]
                ),
                "Radar": make_mass(
                    [({"Pieton", "Biciclist"}, 0.60), ({"Mașină"}, 0.15), (FRAME, 0.25)]
                ),
                "LiDAR": make_mass(
                    [({"Pieton"}, 0.65), ({"Obiect static"}, 0.10), (FRAME, 0.25)]
                ),
            },
        },
        # 3. CONFLICT INTRE SENZORI
        "Conflict între senzori": {
            "description": (
                "Camera identifica un pieton intr-o imagine "
                "afisata pe un autobuz. Radarul detecteaza "
                "un obiect cu viteza si dimensiuni specifice "
                "unui vehicul, iar LiDAR-ul confirma "
                "forma si distanta unui vehicul."
            ),
            "masses": {
                "Cameră": make_mass([({"Pieton"}, 0.90), (FRAME, 0.10)]),
                "Radar": make_mass([({"Mașină"}, 0.85), (FRAME, 0.15)]),
                "LiDAR": make_mass([({"Mașină"}, 0.80), (FRAME, 0.20)]),
            },
        },
        # 4. PIETON PE TIMP DE PLOAIE
        "Pieton pe timp de ploaie": {
            "description": (
                "Un pieton traverseaza strada pe timp de "
                "ploaie. Picaturile de apa afecteaza "
                "imaginile camerei, insa radarul detecteaza "
                "miscarea, iar LiDAR-ul identifica forma "
                "aproximativa a pietonului."
            ),
            "masses": {
                "Cameră": make_mass(
                    [(FRAME, 0.60), ({"Pieton"}, 0.25), ({"Biciclist"}, 0.15)]
                ),
                "Radar": make_mass(
                    [({"Pieton", "Biciclist"}, 0.75), ({"Mașină"}, 0.05), (FRAME, 0.20)]
                ),
                "LiDAR": make_mass(
                    [({"Pieton"}, 0.70), ({"Biciclist"}, 0.10), (FRAME, 0.20)]
                ),
            },
        },
        # 5. BICICLIST PRINTRE MASINI
        "Biciclist printre mașini": {
            "description": (
                "Un biciclist circula printre mai multe "
                "masini. Camera identifica un biciclist, "
                "radarul detecteaza o tinta in miscare, "
                "dar nu poate face o clasificare precisa, "
                "iar LiDAR-ul confirma forma bicicletei."
            ),
            "masses": {
                "Cameră": make_mass(
                    [({"Biciclist"}, 0.85), ({"Pieton"}, 0.05), (FRAME, 0.10)]
                ),
                "Radar": make_mass(
                    [
                        ({"Pieton", "Biciclist", "Mașină"}, 0.70),
                        ({"Obiect static"}, 0.05),
                        (FRAME, 0.25),
                    ]
                ),
                "LiDAR": make_mass(
                    [({"Biciclist"}, 0.80), ({"Pieton"}, 0.05), (FRAME, 0.15)]
                ),
            },
        },
        # 6. MASINA PARCATA
        "Mașină parcată": {
            "description": (
                "Un vehicul este stationat pe marginea "
                "drumului. Camera identifica o masina, "
                "radarul detecteaza un obiect stationar, "
                "iar LiDAR-ul confirma forma si pozitia "
                "vehiculului."
            ),
            "masses": {
                "Cameră": make_mass(
                    [({"Mașină"}, 0.85), ({"Obiect static"}, 0.05), (FRAME, 0.10)]
                ),
                "Radar": make_mass(
                    [
                        ({"Mașină", "Obiect static"}, 0.75),
                        ({"Pieton"}, 0.05),
                        (FRAME, 0.20),
                    ]
                ),
                "LiDAR": make_mass(
                    [({"Mașină"}, 0.85), ({"Obiect static"}, 0.05), (FRAME, 0.10)]
                ),
            },
        },
        # 7. CUTIE CAZUTA PE CAROSABIL
        "Cutie căzută pe carosabil": {
            "description": (
                "O cutie de carton se afla pe carosabil. "
                "Camera identifica un obiect necunoscut, "
                "radarul detecteaza un obstacol apropiat, "
                "iar LiDAR-ul indica un obiect static "
                "care nu corespunde formei unui vehicul."
            ),
            "masses": {
                "Cameră": make_mass(
                    [({"Obiect static"}, 0.75), ({"Mașină"}, 0.05), (FRAME, 0.20)]
                ),
                "Radar": make_mass(
                    [
                        ({"Obiect static", "Mașină"}, 0.65),
                        ({"Pieton"}, 0.05),
                        (FRAME, 0.30),
                    ]
                ),
                "LiDAR": make_mass(
                    [({"Obiect static"}, 0.90), ({"Biciclist"}, 0.02), (FRAME, 0.08)]
                ),
            },
        },
        # 8. CEATA DENSA SI INFORMATII CONTRADICTORII
        "Ceață densă și informații contradictorii": {
            "description": (
                "Vehiculul autonom circula prin ceata densa. "
                "Camera nu poate identifica obiectul, radarul "
                "indica prezenta unei masini, iar LiDAR-ul "
                "furnizeaza informatii incomplete si sugereaza "
                "posibilitatea unui obiect static."
            ),
            "masses": {
                "Cameră": make_mass(
                    [(FRAME, 0.85), ({"Mașină"}, 0.10), ({"Obiect static"}, 0.05)]
                ),
                "Radar": make_mass(
                    [({"Mașină"}, 0.75), ({"Pieton"}, 0.05), (FRAME, 0.20)]
                ),
                "LiDAR": make_mass(
                    [({"Obiect static"}, 0.60), ({"Mașină"}, 0.10), (FRAME, 0.30)]
                ),
            },
        },
    }

    return scenarios
