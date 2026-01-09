import os
from datetime import datetime
import analuusaator as a


def kuva_failityybid():
    """
    Kuvab praeguses kaustas leitud faililaiendid
    """
    failid = os.listdir(os.getcwd())
    laiendid = set()

    for f in failid:
        if os.path.isfile(f) and "." in f:
            laiendid.add(os.path.splitext(f)[1])

    print("Leitud failitüübid:", ", ".join(laiendid))


def teosta_taisanaluus():
    laiend = input("Sisesta faililaiend (nt .py): ")
    failid = a.leia_projektifailid(laiend)

    kokku = {
        "failid": len(failid),
        "ridu": 0,
        "tyhjad": 0,
        "TODO": 0,
        "FIXME": 0
    }

    for fail in failid:
        tulemus = a.analuusi_faili_sisu(fail)
        if "viga" not in tulemus:
            kokku["ridu"] += tulemus["ridu"]
            kokku["tyhjad"] += tulemus["tyhjad"]
            kokku["TODO"] += tulemus["TODO"]
            kokku["FIXME"] += tulemus["FIXME"]

    print("\nAnalüüsi tulemus:")
    for k, v in kokku.items():
        print(f"{k}: {v}")

    return kokku


def salvesta_raport(statistika):
    kaust = a.loo_raporti_kataloog()
    aeg = datetime.now().strftime("%Y_%m_%d_%H_%M_%S")
    failinimi = f"{kaust}/raport_{aeg}.txt"

    with open(failinimi, "w", encoding="utf-8") as f:
        for k, v in statistika.items():
            f.write(f"{k}: {v}\n")

    print(f"Raport salvestatud: {failinimi}")


def puhasta_logid():
    kaust = "Analüüsi_Raportid"
    if not os.path.exists(kaust):
        print("Raporteid pole.")
        return

    kinnitus = input("Kas kustutada kõik raportid? (j/e): ")
    if kinnitus.lower() == "j":
        for fail in os.listdir(kaust):
            os.remove(os.path.join(kaust, fail))
        print("Raportid kustutatud.")


def otsi_algustahe_jargi():
    taht = input("Sisesta algustäht: ")
    failid = a.leia_failid_algustahega(taht)

    if not failid:
        print("Faile ei leitud.")
    else:
        print("Leitud failid:")
        for f in failid:
            print(" -", f)


def main():
    kuva_failityybid()
    statistika = None

    while True:
        print("""
        1 – Teosta täisanalüüs
        2 – Salvesta raport faili
        3 – Puhasta logid
        4 – Otsi faili algustähe järgi
        0 – Välju
        """)

        valik = input("Vali tegevus: ")

        if valik == "1":
            statistika = teosta_taisanaluus()
        elif valik == "2":
            if statistika:
                salvesta_raport(statistika)
            else:
                print("Tee enne analüüs.")
        elif valik == "3":
            puhasta_logid()
        elif valik == "4":
            otsi_algustahe_jargi()
        elif valik == "0":
            print("Head aega!")
            break
        else:
            print("Tundmatu valik")


if __name__ == "__main__":
    main()

