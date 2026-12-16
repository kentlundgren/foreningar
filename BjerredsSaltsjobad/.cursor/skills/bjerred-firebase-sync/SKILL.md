---
name: bjerred-firebase-sync
description: Månadsrutinen för Bjerreds inpasseringsdata - kontrollera att förra månaden är inmatad i Firebase och synka BASE_DATA och data.md. Använd när Kent skriver "kör månadsrutinen" eller "månadssynken" för Bjerred, lägger in ny månadsdata, frågar om sidorna är i synk med Firebase eller varför en månad saknas. Run monthly sync for Bjerred entry statistics.
created: 2026-06-05
updated: 2026-12-16
---

# Månadsrutinen för Bjerreds inpasseringsdata

Firebase Realtime Database (projekt `skylt-e0c45`) är källan. Sidorna på nätet läser den direkt.
`BASE_DATA` i `inpasseringar/index.html` och `data.html` är reservkopian som visas om Firebase inte nås,
och `inpasseringar/data.md` är den läsbara tabellen.

Alla steg körs, i ordning. Kommandona utgår från mappen `BjerredsSaltsjobad`.

## Steg 1 – Kontrollera inmatningen och jämför

```powershell
python .cursor/skills/bjerred-firebase-sync/manadssynk.py
```

Skriptet ändrar ingenting. Det listar varje cell som skiljer mellan filerna och Firebase,
och säger om förra månaden är inmatad i alla kategorier.

- **Raden `SAKNAS i Firebase …` (slutkod 2):** säg till Kent vilka kategorier som saknas. Inmatningen
  görs av Kent på [data.html](https://kentlundgren.github.io/foreningar/BjerredsSaltsjobad/inpasseringar/data.html)
  (inloggning). Claude skriver aldrig i Firebase. Synken av det som finns körs ändå.
- **Ett värde går från ett tal till `None` eller till ett annat tal:** visa det för Kent innan steg 2.
  Det kan vara en rättelse i databasen eller ett misstag vid inmatningen.

## Steg 2 – Uppdatera filerna

```powershell
python .cursor/skills/bjerred-firebase-sync/manadssynk.py --skriv
```

Skriptet för över värdena till `index.html`, `data.html` och `data.md`, räknar om summorna,
märker preliminära månader och sätter datum i `data.md`.

## Steg 3 – Kontrollera

1. Kör steg 1 igen. Det ska stå `0 skillnader`.
2. Titta på `git diff`: bara siffror, datum och eventuell fotnot ska ha ändrats.
3. Öppna `inpasseringar/index.html` och se att den nya månaden syns i båda diagrammen.

## Steg 4 – Logga

Lägg en rad i ändringsloggen i `BjerredsSaltsjobad/CLAUDE.md`, till exempel
`| ÅÅÅÅ-MM-DD | Månadssynk: november 2026 |`. Committa och pusha inte.

## Det skriptet inte gör

- **Nytt år eller ny kategori:** lägg till raderna för hand i `BASE_DATA` (båda filerna) och i `data.md`,
  med `null` respektive `–`, och kör sedan steg 2.
- **Delningsbilderna** (`og_trangsel.py`, `og_data.py`): rita om vid behov, till exempel när det
  löpande årstalet har flyttat sig märkbart.
- **Byta namn på nycklar i Firebase:** `Medlemmar – Wonder` är det historiska namnet i databasen. Byt det
  inte utan att flytta datan, och tänk på att analyssidan i repot `Bjerred-el` läser samma databas.
