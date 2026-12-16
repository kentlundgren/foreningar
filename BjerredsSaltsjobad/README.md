# Bjerreds Saltsjöbad

Webbapplikationer för Bjerreds Saltsjöbad – en badanläggning i Skåne.

- **Live:** [https://kentlundgren.github.io/foreningar/BjerredsSaltsjobad/](https://kentlundgren.github.io/foreningar/BjerredsSaltsjobad/)

Senast uppdaterad: 2026-12-16

---

## Mappstruktur

```
BjerredsSaltsjobad/
├── index.html               ← Landningssida – startpunkt för hela projektet
├── og-teknik.jpg            ← Delningsbild (Open Graph, 1200×630): kallbad, inpassering, elförbrukning
├── inpassering/             ← Digitala entrésyltar (hur man betalar & kommer in)
│   ├── index.html           ← Skylt-sida med foto av gamla skylten + knappar till digitala
│   ├── skylt.html           ← Entréskylt på svenska (A4/A5-utskrift)
│   ├── skylt_eng.html       ← Entréskylt på engelska (A4/A5-utskrift)
│   └── gammal_skylt.jpg     ← Foto på den gamla fysiska skylten vid grinden
├── inpasseringar/           ← Inpasseringsstatistik och datahantering
│   ├── index.html           ← Webbapp med diagram och månadsvis statistik (Chart.js)
│   ├── data.html            ← Redigerbar datatabell kopplad till Firebase Realtime Database
│   ├── engangsintraden.html ← Linjediagram: engångsinträden 2026 (anonymiserade)
│   ├── trangsel.html        ← Trängsel i bastun före/efter ombyggnaden (bastubilder, reglage, diagram)
│   ├── og_trangsel.py       ← Ritskript för delningsbilden og-trangsel.jpg (Pillow)
│   ├── og_data.py           ← Ritskript för delningsbilden og-data.jpg (Pillow)
│   ├── databas.html         ← Arbetsdokument: Firebase-checklista, config, migrationsskript
│   ├── data.md              ← Läsbar referenstabell med all inpasseringsdata (backup)
│   └── README.md            ← Beskrivning av statistiksidorna och månadsrutinen
├── .cursor/skills/bjerred-firebase-sync/  ← Månadsrutinen: SKILL.md och manadssynk.py
└── medlemmar/               ← Medlemsstatistik och visualisering
    ├── index.html           ← Interaktivt diagram: nyregistreringar och ackumulerad tillväxt
    ├── GitHub.html          ← Guide för Git och GitHub
    ├── dataformat.html      ← Information om dataformat
    └── privatadata.html     ← Hantering av privat data
```

---

## inpassering/ – Entrésyltar

Digitala versioner av skylten vid grinden som visar hur besökare betalar för att komma in. Finns på svenska (`skylt.html`) och engelska (`skylt_eng.html`). Skyltarna är optimerade för mobil och kan skrivas ut på A4 eller A5.

Betalmetoder som visas:
- **Wondr-appen** – 100 kr (rekommenderas, öppnar dörren direkt)
- **SMS** – 120 kr (skicka `ccasvo` till `72456`)
- **Swish / Kort** – 120 kr (via cckod.se, terminal-ID `ASVO`)

Wondr-priset är medvetet lägre för att uppmuntra registrering i föreningens system.

---

## inpasseringar/ – Statistik och datahantering

Webbapp för att visualisera och administrera inpasseringsstatistik.

### index.html – Statistikdiagram

- Månadsvis jämförelse av inpasseringar för åren 2024, 2025 och 2026
- Uppdelning per kategori: Restaurangen/badbiljetter, SMS/Swish-biljetter, Medlemmar – armband, Medlemmar – Wondr
- Interaktiva diagram byggda med Chart.js 4.4
- Visuell markering för ombyggnadsperiod (feb–jul 2025) och ofullständig data

### data.html – Redigerbar tabell (Firebase-kopplad)

Det här är hela poängen med Firebase-backenden: **flera personer på olika enheter och platser kan uppdatera data direkt i webbläsaren** – utan att behöva installera någon app eller ha tillgång till källkoden.

- Excel-liknande tabellvy med inline-redigering per cell
- Data läses från **Firebase Realtime Database** via `onValue()` – uppdateras live för alla öppna flikar
- Skrivning kräver inloggning (Firebase Authentication, e-post/lösenord)
- `BASE_DATA` (hårdkodad) används som fallback om Firebase inte kan nås
- Grön statusdot i headern visar att Firebase-anslutning är aktiv

### engangsintraden.html – Engångsinträden 2026

- Linjediagram över engångsinträden per månad 2026, med antalen lästa live från Firebase
- Besökarnamn anonymiserade med koder (B001, B002 …)
- Visar återkommande besökare via valbar tabell
- Detaljdata med koder finns för 1 januari–27 maj 2026 (248 biljetter, 185 unika besökare)

### [trangsel.html](https://kentlundgren.github.io/foreningar/BjerredsSaltsjobad/inpasseringar/trangsel.html) – Trängsel i bastun

Visar på ett lekfullt men korrekt sätt hur fullt det är i bastun före och efter ombyggnaden 2025 (2024 mot LÅT, löpande årstal = de 12 senaste hela månaderna).

- Två bastur ritade som SVG, med bänkplatser som fylls efter besökarens antaganden (vistelse per besök, längre vistelse nu, toppstund)
- Fyra tal med förklaring vid hovring, fokus och tryck (inpasseringar per dag, platser, platser per badare i bastun, besök per plats och dag), Fullsatt-kvällen, månadsdiagram och en tabell som visar beräkningen steg för steg
- Läser Firebase live via REST och räknar om sig själv när en ny månad rapporterats. Ingen egen kopia av `BASE_DATA`
- Beräkningen följer elanalysen i [Bjerred-el](https://kentlundgren.github.io/Bjerred-el/fore_och_efter_ombyggnad.html): kapacitet 36 → 54, 50/50 herrar och damer, 14 (från maj 2026 14,5) drifttimmar. Beläggningen är ett medelvärde, inte en toppnivå
- Delningsbild: [og-trangsel.jpg](https://kentlundgren.github.io/foreningar/BjerredsSaltsjobad/inpasseringar/og-trangsel.jpg), ritad av [og_trangsel.py](https://github.com/kentlundgren/foreningar/blob/main/BjerredsSaltsjobad/inpasseringar/og_trangsel.py). Procenttalen på bilden ligger fast och måste ritas om när LÅT flyttat sig märkbart
- Knapp **🔥 Trängsel** uppe till höger på [inpasseringsstatistiken](https://kentlundgren.github.io/foreningar/BjerredsSaltsjobad/inpasseringar/index.html)

### Viktig datakontext

- **2024**: Komplett helårsdata (tre kategorier)
- **2025**: Bastun stängd för ombyggnad mitten februari – mitten juli → 0-värden i mars–juni är korrekta
- **2025**: Nytt system **Wondr** lanserades juli 2025 → ny kategori från jul 2025
- **2026**: Armband fasades ut 1 februari 2026
- **2026**: Alla kategorier inmatade till och med november (kontrollerat 2026-12-16)

---

## medlemmar/ – Medlemsstatistik

Webbapp för att visualisera tillväxten av aktiva medlemmar registrerade i Wondr.

**Live-sida:** [https://kentlundgren.github.io/foreningar/BjerredsSaltsjobad/medlemmar/](https://kentlundgren.github.io/foreningar/BjerredsSaltsjobad/medlemmar/)

- Interaktivt diagram: nyregistreringar per månad och ackumulerad tillväxt
- Filter för år (2025 / 2026 / hela perioden)
- Uppdelning per typ: familjemedlemskap och enskilt medlemskap
- Trippelklick på stapel visar förnamn för den månaden (nov 2025 hårdkodat; övriga månader kräver lokal datafil)

> **OBS – Personuppgifter:** Rådata och namnlistor från Wondr lagras
> enbart lokalt och ingår inte i detta repo (se `.gitignore` i `medlemmar/`).

### Aktuell statistik (augusti 2026)

| Typ | Antal |
|-----|-------|
| Familjemedlemskap | 445 \* |
| Enskilda medlemskap | 861 \* |
| **Totalt** | **1 326** |
| Netto nya efter bastuöppning (juli 2025) | 769 |

\* Fördelningen mellan familj och enskilt är uppskattad. Totalen kommer från Wondr.

Källa: [Wondr Subscribers/Count2](https://bjerredssaltsjobad.wondr.se/w_report/reports/report/Subscribers/Count2) *(kräver inloggning)*

---

## Firebase-backend

Inpasseringsdata lagras i **Firebase Realtime Database** (projekt: `skylt-e0c45`, region: europe-west1). Konfigurationen finns i `inpasseringar/data.html` och `inpasseringar/databas.html`.

**Firebase Console:** https://console.firebase.google.com/project/skylt-e0c45

**Implementationsstatus (klart 2026-05-15):** Alla 8 steg genomförda ✅

**Aktiva användare:**
| Användare | Roll |
|---|---|
| `lundgren.kent@gmail.com` | Administratör |
| `bjorn.syren1@gmail.com` | Björn Syren – inpasseringsansvarig |

**Authorized domains (Firebase Authentication):**
- `localhost` – lokal testning
- `kentlundgren.github.io` – GitHub Pages (tillagd 2026-05-15)

---

## Teknisk information

- **Teknik:** Ren HTML/CSS/JavaScript (ingen byggprocess krävs)
- **Bibliotek:** Chart.js 4.4 (Cloudflare CDN), Firebase JS SDK v11.0.0 (Google CDN)
- **Datalagring:** Firebase Realtime Database (primär) + `BASE_DATA` hårdkodad fallback
- **Publicering:** GitHub Pages
- **Parallell utvecklingsmiljö:** Claude Cowork (AI-assisterat innehållsarbete) + Cursor (kodredigering, Git)

---

## Månadsrutinen för inpasseringarna

1. Förra månadens siffror matas in på [data.html](https://kentlundgren.github.io/foreningar/BjerredsSaltsjobad/inpasseringar/data.html) (inloggning). Sidorna visar dem direkt.
2. Säg till Claude: *"Kör månadsrutinen"*. Skriptet [manadssynk.py](https://github.com/kentlundgren/foreningar/blob/main/BjerredsSaltsjobad/.cursor/skills/bjerred-firebase-sync/manadssynk.py) kontrollerar att månaden är komplett och kopierar siffrorna till reservkopian (`BASE_DATA`) och [data.md](https://github.com/kentlundgren/foreningar/blob/main/BjerredsSaltsjobad/inpasseringar/data.md). Det steget startar inte av sig självt.

Alla steg står i [skillen bjerred-firebase-sync](https://github.com/kentlundgren/foreningar/blob/main/BjerredsSaltsjobad/.cursor/skills/bjerred-firebase-sync/SKILL.md).

---

## AI-verktyg och projektminne

Det här projektet använder Claude (i Cursor och Claude Code) för AI-assisterad kodning och dataanalys.

| Fil | Syfte |
|---|---|
| [CLAUDE.md](https://github.com/kentlundgren/foreningar/blob/main/BjerredsSaltsjobad/CLAUDE.md) | AI-agentens projektminne: regler, status och ändringslogg |
| [RULES-OVERVIEW.md](https://github.com/kentlundgren/foreningar/blob/main/BjerredsSaltsjobad/RULES-OVERVIEW.md) | Register över regler och skills för projektet |
| [SKILL.md för månadsrutinen](https://github.com/kentlundgren/foreningar/blob/main/BjerredsSaltsjobad/.cursor/skills/bjerred-firebase-sync/SKILL.md) | Skill för månadsrutinen ovan. Claude Code hittar den via en pekare i `.claude/skills/` |

---

## Repo

- GitHub: https://github.com/kentlundgren/foreningar/tree/main/BjerredsSaltsjobad
- Lokal sökväg: `C:\Users\kentl\OneDrive\AI\Claude\foreningar\BjerredsSaltsjobad`
