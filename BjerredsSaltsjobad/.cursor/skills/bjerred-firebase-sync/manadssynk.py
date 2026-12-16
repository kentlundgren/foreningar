"""Månadssynk för Bjerreds inpasseringsdata.

Firebase är källan. Skriptet jämför den med BASE_DATA i index.html och data.html
och med tabellerna i data.md, och uppdaterar filerna med --skriv.
Inga siffror står i skriptet, så det behöver inte ändras från månad till månad.

Användning:
    python manadssynk.py            jämför bara, ändrar ingenting
    python manadssynk.py --skriv    för över värdena från Firebase till filerna

Slutkod: 0 = allt lika, 1 = skillnader kvar, 2 = förra månaden saknas i Firebase.
"""
import argparse
import datetime
import json
import re
import sys
import urllib.request
from pathlib import Path

URL = ("https://skylt-e0c45-default-rtdb.europe-west1.firebasedatabase.app/"
       "bjerred-inpasseringar/data.json")
MANADER = ["Jan", "Feb", "Mar", "Apr", "Maj", "Jun",
           "Jul", "Aug", "Sep", "Okt", "Nov", "Dec"]
LANGA_MANADER = ["Januari", "Februari", "Mars", "April", "Maj", "Juni", "Juli",
                 "Augusti", "September", "Oktober", "November", "December"]
ENGANGS = "Engångsbadare – Wondr"   # bokförs separat, räknas inte i totalen


def las(fil):
    """Läser en fil och minns om den har Windows-radslut (CRLF)."""
    text = fil.read_bytes().decode("utf-8")
    return text.replace("\r\n", "\n"), "\r\n" in text


def spara(fil, text, crlf):
    """Skriver filen med samma radslut som den hade."""
    if crlf:
        text = text.replace("\n", "\r\n")
    fil.write_bytes(text.encode("utf-8"))


def varde(data, ar, kategori):
    """Hämtar tolv månadsvärden ur Firebase. None betyder inte rapporterat."""
    nod = data.get(ar, {})
    # Snedstreck i kategorinamnet är en nivå i Firebase
    for del_ in kategori.split("/"):
        nod = nod.get(del_) if isinstance(nod, dict) else None
    if nod is None:
        return None
    rad = [None] * 12
    # Firebase svarar med lista eller objekt beroende på vilka index som finns
    par = enumerate(nod) if isinstance(nod, list) else nod.items()
    for i, v in par:
        rad[int(i)] = None if v in (None, "null") else int(v)
    return rad


def synka_html(text, data, namn, avvikelser, ar_i_fil):
    """Jämför och byter värdena i BASE_DATA. Kolumnbredden behålls."""
    start = text.index("BASE_DATA = {")
    slut = text.index("};", start)
    ar = None
    ut = []
    for rad in text[start:slut].split("\n"):
        m_ar = re.match(r"\s*(20\d\d)\s*:\s*\{", rad)
        if m_ar:
            ar = m_ar.group(1)
        m = re.match(r"(\s*'([^']+)'\s*:\s*\[)([^\]]*)(\].*)$", rad)
        if m and ar:
            kategori = m.group(2)
            ar_i_fil.add((ar, kategori))
            nytt = varde(data, ar, kategori)
            if nytt is None:
                avvikelser.append(f"{namn}: {ar} {kategori} finns inte i Firebase")
            else:
                delar = m.group(3).split(",")
                for i, del_ in enumerate(delar):
                    gammalt = None if del_.strip() == "null" else int(del_)
                    if gammalt != nytt[i]:
                        avvikelser.append(f"{namn}: {ar} {kategori} {MANADER[i]}: "
                                          f"{gammalt} → {nytt[i]}")
                        ny = "null" if nytt[i] is None else str(nytt[i])
                        delar[i] = ny.rjust(len(del_)) if i else ny.rjust(len(del_.rstrip()))
                        if i and not delar[i].startswith(" "):
                            delar[i] = " " + delar[i]
                rad = m.group(1) + ",".join(delar) + m.group(4)
        ut.append(rad)
    return text[:start] + "\n".join(ut) + text[slut:]


def tal(v):
    """Svensk tusenavgränsare; streck när värdet saknas."""
    return "–" if v is None else f"{v:,}".replace(",", " ")


def md_nyckel(data, ar, namn):
    """Översätter radnamnet i data.md till kategorinamnet i Firebase."""
    rent = namn.strip(" *\\")
    kandidater = [rent]
    if rent == "Medlemmar – Wondr":
        kandidater = ["Medlemmar – Wonder"]        # historiskt namn i databasen
    if rent == "SMS/Swish-biljetter":
        kandidater.append("SMS/Swish-biljett")     # 2025 heter nyckeln i singular
    for k in kandidater:
        if varde(data, ar, k) is not None:
            return k
    return None


def synka_md(text, data, avvikelser, idag):
    """Bygger om datarader och TOTALT-rader i data.md; övrig text behålls."""
    original = text
    delar = re.split(r"(?m)^(## Inpasseringar 20\d\d)$", text)
    preliminara = []
    for n in range(1, len(delar), 2):
        ar = delar[n][-4:]
        rader = delar[n + 1].split("\n")
        rubriker = []      # (radnummer, FB-kategori, namn i tabellen)
        for i, rad in enumerate(rader):
            celler = [c.strip() for c in rad.split("|")[1:-1]]
            if len(celler) != 14 or celler[0] in ("Kategori",) or celler[0].startswith("-"):
                continue
            if "TOTALT" in celler[0]:
                summor, saknas = [], []
                med = [(k, v) for k, v in rubriker if k != ENGANGS]
                for m in range(12):
                    v = [varde(data, ar, k)[m] for k, _ in med]
                    finns = [x for x in v if x is not None]
                    summor.append(sum(finns) if finns else None)
                    if finns and len(finns) < len(v):
                        saknas.append(m)
                ut = [f"**{tal(s)}**" if s is not None else "–" for s in summor]
                for m in saknas:
                    ut[m] += " †"
                    preliminara.append(f"{LANGA_MANADER[m]} {ar}")
                total = sum(s for s in summor if s is not None)
                rader[i] = "| **TOTALT** | " + " | ".join(ut) + f" | **{tal(total)}** |"
                continue
            nyckel = md_nyckel(data, ar, celler[0])
            if nyckel is None:
                avvikelser.append(f"data.md: {ar} {celler[0]} finns inte i Firebase")
                continue
            rubriker.append((nyckel, celler[0]))
            v = varde(data, ar, nyckel)
            summa = tal(sum(x for x in v if x is not None))
            if nyckel == ENGANGS:
                ut = ["–" if x is None else f"*{tal(x)}*" for x in v] + [f"*{summa} \\**"]
            else:
                ut = [tal(x) for x in v] + [f"**{summa}**"]
            ny = f"| {celler[0]} | " + " | ".join(ut) + " |"
            if ny != rad:
                avvikelser.append(f"data.md: {ar} {celler[0].strip(' *')} skiljer")
                rader[i] = ny
        delar[n + 1] = "\n".join(rader)
    text = "".join(delar)

    # Fotnoten om preliminära månader skrivs om från grunden
    text = re.sub(r"\n† [^\n]*\n", "", text)
    if preliminara:
        fotnot = ("\n† *Preliminärt: alla kategorier är inte rapporterade för "
                  + ", ".join(preliminara) + ".*\n")
        text = re.sub(r"(\n\\\* \*Engångsbadare[^\n]*\n)",
                      lambda m: m.group(1) + fotnot, text, count=1)

    if text != original:
        text = re.sub(r"Senast uppdaterad: \*\*[\d-]+\*\*",
                      f"Senast uppdaterad: **{idag.isoformat()}**", text)
        sista = max((a, m) for a in data for k in ("Medlemmar – Wonder",)
                    for m, x in enumerate(varde(data, a, k) or []) if x is not None)
        text = re.sub(r"(Dataperiod: \*\*[^–]+– )[^*]+\*\*",
                      lambda m: f"{m.group(1)}{LANGA_MANADER[sista[1]]} {sista[0]}**", text)
    return text


def main():
    p = argparse.ArgumentParser(description="Månadssynk Firebase → filer")
    p.add_argument("--skriv", action="store_true", help="uppdatera filerna")
    # Standard: inpasseringar/ tre nivåer upp från skillens mapp
    p.add_argument("--mapp", default=str(Path(__file__).resolve().parents[3] / "inpasseringar"))
    args = p.parse_args()
    for ström in (sys.stdout, sys.stderr):
        ström.reconfigure(encoding="utf-8")

    with urllib.request.urlopen(URL, timeout=20) as svar:
        data = json.load(svar)
    idag = datetime.date.today()
    mapp = Path(args.mapp)

    avvikelser, i_data_html = [], set()
    for namn in ("index.html", "data.html", "data.md"):
        fil = mapp / namn
        text, crlf = las(fil)
        if namn == "data.md":
            ny = synka_md(text, data, avvikelser, idag)
        else:
            i_fil = set()
            ny = synka_html(text, data, namn, avvikelser, i_fil)
            if namn == "data.html":
                i_data_html = i_fil
        if args.skriv and ny != text:
            spara(fil, ny, crlf)
            print(f"Uppdaterade {namn}")

    # Ett nytt år kan skriptet inte lägga till själv
    for ar, kategorier in data.items():
        if not any(a == ar for a, _ in i_data_html):
            avvikelser.append(f"År {ar} finns i Firebase men inte i BASE_DATA: lägg till det för hand")

    for rad in avvikelser:
        print(rad)
    print(f"{len(avvikelser)} skillnader mot Firebase"
          + (" (före uppdateringen)" if args.skriv else ""))

    # Har förra månaden matats in?
    forra = idag.replace(day=1) - datetime.timedelta(days=1)
    ar, m = str(forra.year), forra.month - 1
    saknas = [k for a, k in sorted(i_data_html)
              if a == ar and (varde(data, a, k) or [None] * 12)[m] is None]
    if saknas or not any(a == ar for a, _ in i_data_html):
        print(f"SAKNAS i Firebase för {LANGA_MANADER[m].lower()} {ar}: "
              + (", ".join(saknas) or "hela året"))
        return 2
    print(f"{LANGA_MANADER[m]} {ar} är inmatad i alla kategorier")
    return 1 if avvikelser and not args.skriv else 0


if __name__ == "__main__":
    sys.exit(main())
