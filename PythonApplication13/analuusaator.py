import glob
import os


def leia_projektifailid(laiend):
    """
    Leiab kõik failid antud laiendiga.
    Nt .py, .txt jne
    """
    return glob.glob(f"**/*{laiend}", recursive=True)


def analuusi_faili_sisu(failitee):
    """
    Analüüsib faili sisu:
    - ridade koguarv
    - tühjade ridade arv
    - TODO ja FIXME esinemised
    """
    try:
        with open(failitee, "r", encoding="utf-8", errors="ignore") as f:
            read = f.readlines()

        koguridu = len(read)
        tyhjad = sum(1 for rida in read if rida.strip() == "")
        todo = sum(rida.count("TODO") for rida in read)
        fixme = sum(rida.count("FIXME") for rida in read)

        return {
            "fail": failitee,
            "ridu": koguridu,
            "tyhjad": tyhjad,
            "TODO": todo,
            "FIXME": fixme
        }

    except Exception as e:
        return {"fail": failitee, "viga": str(e)}


def loo_raporti_kataloog(nimi="Analüüsi_Raportid"):
    """
    Loob raportite kataloogi, kui seda ei eksisteeri
    """
    if not os.path.exists(nimi):
        os.mkdir(nimi)
    return nimi


def leia_failid_algustahega(taht):
    """
    Leiab kõik failid, mis algavad antud tähega
    """
    return glob.glob(f"{taht}*.*")

