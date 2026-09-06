import datetime
dnes = datetime.datetime.now()
sezonnost = {
    1: {"nazev": "leden", "vynos": 1.0, "uspesnost": 62},
    2: {"nazev": "únor", "vynos": 0.1, "uspesnost": 54},
    3: {"nazev": "březen", "vynos": 1.1, "uspesnost": 64},
    4: {"nazev": "duben", "vynos": 1.5, "uspesnost": 70},
    5: {"nazev": "květen", "vynos": 0.2, "uspesnost": 60},
    6: {"nazev": "červen", "vynos": 0.1, "uspesnost": 54},
    7: {"nazev": "červenec", "vynos": 1.2, "uspesnost": 60},
    8: {"nazev": "srpen", "vynos": -0.1, "uspesnost": 55},
    9: {"nazev": "září", "vynos": -0.7, "uspesnost": 45},
    10: {"nazev": "říjen", "vynos": 0.9, "uspesnost": 60},
    11: {"nazev": "listopad", "vynos": 1.7, "uspesnost": 71},
    12: {"nazev": "prosinec", "vynos": 1.4, "uspesnost": 74}
}

def ziskej_sezonni_vynos(mesic):
    return sezonnost[mesic]["vynos"], sezonnost[mesic]["uspesnost"]


