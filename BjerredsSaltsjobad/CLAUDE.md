# CLAUDE.md – Bjerreds Saltsjöbad

*Version 2026-06-23*

Denna fil är projektets **minne** – den beskriver arkitektur, beslut och aktuell status
för att Claude och Kent ska kunna fortsätta arbetet i en ny session utan att tappa tråden.

---

## Regel: Uppdatera CLAUDE.md efter varje större session

> **INSTRUKTION TILL CLAUDE:** När en session innehållit skapande av nya filer,
> strukturella förändringar, principbeslut (t.ex. anonymisering, .gitignore-regler)
> eller uppdatering av befintliga sidor – uppdatera denna fil innan sessionen avslutas.
> Fråga Kent om det är oklart vad som är "stort nog" att dokumentera.
>
> Syftet är att en ny session ska kunna börja med att läsa denna fil och direkt förstå:
> - Vilka sidor som finns och vad de gör
> - Vilka designbeslut som tagits och varför
> - Vad som är känslig data och hur den hanteras
> - Vad som gjordes senast och vad som kan vara nästa steg

---

## Ändringslogg

| Datum | Vad gjordes |
|---|---|
| 2026-05-15 | Firebase Realtime Database i produktion – alla 8 steg klara |
| 2026-05-28 | Lagt till `engangsintraden.html` med anonymiserade engångsinträden (B001–B185) |
| 2026-05-28 | Lagt till `PRIVAT-namnmapping.json` lokalt (ej i repo) + .gitignore-regler |
| 2026-05-28 | `inpasseringar/index.html`: nav-länk till engangsintraden.html tillagd |
| 2026-05-28 | `BjerredsSaltsjobad/index.html`: nav-kort för Medlemmar tillagt |
| 2026-05-28 | `BjerredsSaltsjobad/README.md`: mappstruktur utökad med alla undermappar |
| 2026-05-28 | `medlemmar/` flyttad till BjerredsSaltsjobad/; README uppdaterad (v3.1) |
| 2026-05-28 | `medlemmar/index.html`: tillbakalänk till startsidan tillagd i headern |
| 2026-05-28 | `medlemmar/index.html`: GitHub-länk tillagd (nedre vänstra hörnet) |
| 2026-05-28 | `medlemmar/index.html`: initialer borttagna ur november-datan (bara förnamn kvar) |
| 2026-05-28 | `.gitignore`: datafiler med personuppgifter i `medlemmar/` blockerade |
| 2026-05-28 | Datafiler med riktiga namn: 8 filer avregistrerade med `git rm --cached` |
| 2026-06-03 | Förklaring av dubbel datalagring (BASE_DATA + Firebase) tillagd |
| 2026-06-03 | Regel tillagd: aldrig diffus/osynlig text – ljusa kodblockar kräver explicit mörk color |
| 2026-06-05 | Länk till Wondr-statistik (inpasseringar/data.html) tillagd bredvid "Membermar – Wonder" |
| 2026-06-05 | Länk till Wondr ekonomirapport tillagd bredvid "Engångsbadare – Wondr" |
| 2026-06-05 | Regel tillagd: systemet heter Wondr (inte Wonder) – se avsnittet Systemnomenklatur |
| 2026-06-05 | Regel tillagd: filer i README.md ska vara klickbara länkare |
| 2026-06-05 | `inpasseringar/data.md` skapad – läsbar referenstabell med all inpasseringsdata |
| 2026-06-05 | Skill `bjerred-firebase-sync` skapad – månadssynk BASE_DATA/Firebase |
| 2026-06-23 | Skill `firebase-backend` skapad lokalt – generell Firebase-setup (RTDB + Firestore), se `.cursor/skills/firebase-backend/SKILL.md` |
| 2026-09-07 | `inpasseringar/data.html` + `index.html`: BASE_DATA 2026 hårdkodad t.o.m. augusti (jun–aug från Firebase). Aug för Restaurangen/badbiljetter saknas fortfarande (null) |
| 2026-09-07 | `inpasseringar/index.html`: kategoridiagrammet markerar nu "preliminära" månader – gul notis under diagrammet + `preliminaryMarks`-plugin som ritar en "Preliminärt"-etikett över ofullständiga staplar. Dynamiskt: försvinner när alla kategorier för månaden är inrapporterade |
| 2026-09-07 | `medlemmar/index.html` (v3.2): månadsdata jun–aug 2026 tillagd. Totallinjen från Wondr Count2 (jun 1335, jul 1336, aug 1326). Familj/enskilt jun–aug osäker (ingen split i Count2) – aug från Wondr Subscription/Active exkl. gratis + registrering av familjemedl., jun–jul interpolerat – ritas streckad med ihåliga punkter (`segment.borderDash`). Stapeldiagrammet: jun–aug som en stapel "Total nettoförändring". Statistikkort → aug 2026. Fotnoten länkar Count2-referensen till `bilder/medlemmar_202603_202608.jpg` (öppen källa, Wondr kräver inloggning) |
| 2026-10-04 | Skill `bjerred-webbplats` skapad (verktygsneutral, i `.agents/skills/`, pekare i `.claude/skills/`, `AGENTS.md` i roten): hur bjerredskallbadhus.se är byggd, domänkarta för kallbadhus.se och bjerredssaltsjobad.se (omdirigeringar, e-post hos Microsoft 365/Google), checklista inför leverantörsbyte |
| 2026-10-18 | BASE_DATA: sep 2026 + aug Restaurangen/badbiljetter synkad från Firebase i `inpasseringar/index.html` och `data.html` |
| 2026-11-11 | BASE_DATA: okt 2026 (SMS/Swish 653, armband 5, Wondr 3 589, Engångsbadare 419) synkad från Firebase i `index.html` och `data.html`; `data.md` uppdaterad jun–okt (okt preliminär, Restaurangen saknas); skillens `$base` uppdaterad |
| 2026-11-11 | `inpasseringar/index.html`: borttaget "+ Lägg till / uppdatera data", inmatningsmodalen, "Återställ originaldata" och localStorage-overrides (rester från före Firebase); "Senast uppdaterad" läser Firebase-datumet. Inmatning sker bara i `data.html` |
| 2026-11-11 | Hörnparet `{ } GitHub` + `</> teknik` (modal) tillagt på `inpassering/index.html`, `inpasseringar/data.html`, `inpasseringar/databas.html`, `medlemmar/index.html` (v3.3), `medlemmar/GitHub.html`, `dataformat.html`, `privatadata.html`, `brev_till_Wondr_260105.html` och `ratt_repo.html` (v1.1). Gamla `.github-link` borttagna. Knappen Bjud in på `inpasseringar/data.html` flyttad till höger om hörnparet. `medlemmar/index.html` länkar nu till GitHub.html, dataformat.html, privatadata.html och brevet via teknik-modalen |
| 2026-11-11 | Borttagna: `inpassering/data.html` (avkapad, aldrig hel, ersatt av `inpasseringar/data.html`) och `medlemmar/medlemmar.html` (tom). Båda finns kvar i git-historiken |
| 2026-11-11 | `inpasseringar/engangsintraden.html`: delningsbild `og-engangsintraden.jpg` + Open Graph/Twitter-taggar (bara antal per månad, inga koder) |
| 2026-11-11 | `inpasseringar/index.html`: delningsbild `og-inpasseringar.jpg` + Open Graph/Twitter-taggar |
| 2026-11-12 | Ny sida `inpasseringar/trangsel.html` (v1.0): trängsel i bastun före/efter ombyggnaden. Läser Firebase via REST (ingen egen BASE_DATA), räknar LÅT och beläggning (28 % → 21 % vid 1 tim, 56 % → 42 % vid 2 tim, −25,7 %), reglage för vistelse/längre vistelse nu/toppstund, brytpunkt (~35 % längre vistelse äter upp vinsten). Delningsbild `og-trangsel.jpg` ritas av `og_trangsel.py`. Knapp "🔥 Trängsel" i headern på `inpasseringar/index.html` |
| 2026-11-12 | Nytt avsnitt "Tolka inpasseringar – före och efter ombyggnaden 2025": vad en inpassering är, kapacitet 36 → 54, de två jämförelsebaserna (+11,0 % månadspar, +12,8 % LÅT mot 2024), trängselslutsatsen och dess förutsättningar, samt antagandena på analyssidan i Bjerred-el |
| 2026-11-12 | `inpasseringar/index.html`: tredje sammanfattningskortet är nu **Löpande årstal (LÅT)** = de 12 senaste hela månaderna (hel = alla kategorier har värde, samma regel som "Preliminärt"). Förklaring och jämförelse med föregående LÅT visas vid hovring, fokus eller tryck. Funktioner: `senasteHelaMånad`, `räknaLåt`, `uppdateraLåtKort`. Nu okt 2025–sep 2026 = 58 340 mot 58 688 (−348, −0,6 %). Förklaringen jämför även LÅT och föregående LÅT mot 2024 (51 712, sista hela året före ombyggnaden): +12,8 % respektive +13,5 % |
| 2026-11-12 | `medlemmar/index.html` (v3.4): diskret länk "GitHub-guide" (till `GitHub.html`) strax till höger om `{ } GitHub`-knappen nere till vänster |
| 2026-11-12 | `inpasseringar/trangsel.html` (v1.1): "Tre tal" blev "Fyra tal". Kortet Plats per inpassering (0,25 → 0,34, svårtolkat) ersatt av **Platser per badare i bastun** (platser ÷ snittbadare = 1 ÷ beläggning, 1,8 → 2,4 vid 2 tim, följer reglagen) och **Besök per plats och dag** (mätt, 3,9 → 3,0, oberoende av vistelsetid). Varje kort har förklaring vid hovring, fokus och tryck |
| 2026-11-21 | `inpasseringar/data.html`: delningsbild `og-data.jpg` (kallbadhus på pålar, kortläsare och tabellutdrag jan–mar 2026, avslutade månader) + Open Graph/Twitter-taggar. Bilden ritas av `og_data.py` |
| 2026-11-21 | Extra metataggar på `index.html`, `inpasseringar/index.html`, `data.html`, `engangsintraden.html` och `trangsel.html`: `meta description`, `link rel=canonical`, `og:image:type` och `twitter:image:alt`. `og:url` och `canonical` pekar på samma adress. `inpasseringar/index.html` använder mappadressen `.../inpasseringar/` (`og:url` ändrad från `.../index.html`) |
| 2026-12-16 | `inpasseringar/`: BASE_DATA, `data.md` och synk-skillen synkade (okt Restaurangen och nov 2026). Rättat att kategoridiagrammet i `index.html` alltid visade BASE_DATA i stället för Firebase. Direktlänk `#kategori` |
| 2026-12-16 | Skillen `bjerred-firebase-sync` omgjord till hela månadsrutinen med skriptet `manadssynk.py` (ingen inskriven tabell), pekare i `.claude/skills/` och i användarmappen |

---

## Projektbeskrivning

Webbsida med entréskylt och statistik för **Bjerreds Saltsjöbad** (kallbadhus och bastu i Bjärred utanför Lund).
Webbplats: https://bjerredskallbadhus.se
GitHub Pages: https://kentlundgren.github.io/foreningar/BjerredsSaltsjobad/

> **Webbplats och domäner:** vid frågor om hur bjerredskallbadhus.se är byggd, om domänerna `kallbadhus.se` och `bjerredssaltsjobad.se`, DNS, e-post, hosting eller leverantörsbyte – läs skillen [.agents/skills/bjerred-webbplats/SKILL.md](.agents/skills/bjerred-webbplats/SKILL.md) (verktygsneutral, delas av flera AI-verktyg; pekare i `.claude/skills/`).

---

## Mappstruktur

```
BjerredsSaltsjobad/
├── CLAUDE.md                  ← denna fil (projektminne)
├── README.md                  ← beskrivning och direktlänkar för GitHub
├── index.html                 ← nav-sida / landningssida (rot) – 3 kort: Entréskylt, Inpassering, Medlemmar
├── inpassering/               ← digitala entrésyltar
│   ├── index.html             ← skylt-sida (gamla skylten + knappar till digitala)
│   ├── skylt.html             ← digital entréskylt, svenska (A4/A5-utskrift)
│   ├── skylt_eng.html         ← digital entréskylt, engelska (A4/A5-utskrift)
│   └── gammal_skylt.jpg       ← foto på den gamla fysiska skylten
├── inpasseringar/             ← inpasseringsstatistik och datahantering
│   ├── index.html             ← statistik med diagram (Chart.js) + Firebase-kopplad
│   ├── data.html              ← redigerbar datatabell (Firebase, inloggning krävs för skrivning)
│   ├── engangsintraden.html   ← linjediagram: engångsinträden 2026 (anonymiserade)
│   ├── trangsel.html          ← trängsel i bastun före/efter ombyggnaden (läser Firebase via REST)
│   ├── og_trangsel.py         ← ritskript för og-trangsel.jpg (delningsbilden)
│   ├── og_data.py             ← ritskript för og-data.jpg (delningsbilden för data.html)
│   ├── databas.html           ← Firebase-arbetsdokument
│   └── PRIVAT-namnmapping.json  ← LOKAL FIL ENBART – ingår INTE i repot (se .gitignore)
└── medlemmar/                 ← medlemsstatistik och visualisering
    ├── index.html             ← interaktivt diagram: nyregistreringar + ackumulerad tillväxt
    ├── GitHub.html            ← guide för Git och GitHub
    ├── dataformat.html        ← information om dataformat
    ├── privatadata.html       ← hantering av privat data (sida om GDPR-principer)
    ├── nyamedlemmar.js        ← trippelklick-funktion (läser data/md_komplett_251226.md lokalt)
    ├── kopiera_datafiler.ps1  ← PowerShell-script för lokal filkopiering
    ├── data/                  ← LOKAL MAPP ENBART – ingår INTE i repot (se .gitignore)
    │   ├── md_komplett_251226.md  ← fullständig namnlista (1252 poster) – lokal
    │   ├── md_251226.json         ← samma data, JSON-format – lokal
    │   └── md_summary_251226.md   ← sammanfattning – lokal
    ├── .gitignore             ← blockerar datafiler med personuppgifter
    └── README.md              ← beskrivning och direktlänkar (v3.1, 2026-05-28)

# OBS: Följande filer SAKNAS i repot (lokal enbart, blockerade av .gitignore):
#   inpasseringar/PRIVAT-namnmapping.json
#   medlemmar/medlemsdata.json, medlemsdata_rå.csv, medlemsdata_komplett.md,
#   medlemsdata_sammanfattning.md, Subscription-Active-20251223.xlsx
#   medlemmar/data/ (hela mappen)
```

---

## Navigation mellan sidor

| Sida | Navigation |
|---|---|
| `index.html` (rot) | Hub-sida med 3 nav-kort: Entréskylt, Inpasseringsstatistik, Medlemsstatistik |
| `inpassering/index.html` | Breadcrumb: `🏠 Bjerreds Saltsjöbad › Entréskylt` (länk till `../`) |
| `inpassering/skylt.html` | `← Entréskylt`-länk i utskriftsraden (döljs vid utskrift) |
| `inpassering/skylt_eng.html` | `← Entry signs`-länk i utskriftsraden |
| `inpasseringar/index.html` | `🏠 Startsidan`-knapp + `📊 Visa data`-knapp + `👤 Engångsinträden`-knapp |
| `inpasseringar/data.html` | `🏠 Startsidan` + `← Statistik` i headern |
| `inpasseringar/engangsintraden.html` | Länk tillbaka till `index.html` i inpasseringar/ |
| `medlemmar/index.html` | `← Bjerreds Saltsjöbad`-länk i headerbanderollet + `{ } GitHub`-knapp (nedre vänster) |

Alla sidor ska ha hörnparet: en diskret `{ } GitHub`-länk nere till vänster och en `</> teknik`-knapp (modal) nere till höger. Nya .html-filer får båda från start (se `foreningar/CLAUDE.md` och skillen `kent-bygg-sidor`, regel 6). Alla sidor har paret utom utskriftssidorna `skylt.html` och `skylt_eng.html` (rot och `inpassering/`). Modalens klassnamn är `tm-*` (utom på startsidan och de två sidor som skapades först), för att inte krocka med sidors egna `.modal`.

---

## inpasseringar/engangsintraden.html – Engångsinträden 2026

Skapad 2026-05-27. Visar engångsinträden (Wondr-köp utan medlemskap) per månad.

**Anonymisering:** Besökarnamn ersatta med koder B001–B185.
- Koden är konsekvent: samma person får alltid samma kod oavsett session
- Mappningsfilen `PRIVAT-namnmapping.json` ligger ENBART lokalt i `inpasseringar/`
- Nästa lediga kod: **B186** (uppdatera i PRIVAT-namnmapping.json vid ny datainläsning)

**Data:** t.o.m. 27 maj 2026 · 248 besök totalt · 185 unika besökare

**Funktioner:**
- Linjediagram (Chart.js) med en linje per månad
- Tre statistikkort: totalt antal besök, unika besökare, månaden med flest besök
- Valbar tabell för återkommande besökare (döljs/visas med knapp)
- Infobox: förklarar anonymisering och datakälla

**Teknisk notering:** Rå-datan är hårdkodad i JavaScript-arrayen `ENGANGS_RAWDATA` med koderna (inte namn). `.gitignore` i ClaudeCowork-roten blockerar `PRIVAT-*.json` och `PRIVAT-*.txt`.

---

## medlemmar/ – Medlemsstatistik

Verktyg för att visualisera tillväxten av aktiva Wondr-medlemmar.
Live: https://kentlundgren.github.io/foreningar/BjerredsSaltsjobad/medlemmar/

**Aktuell statistik (aug 2026):**

| Typ | Antal |
|-----|-------|
| Familjemedlemskap | 445 * |
| Enskilda medlemskap | 861 * |
| **Totalt** | **1 326** |
| Netto nya efter bastuöppning (juli 2025) | 769 |

\* Totalen = Wondr Count2 (säker). Familj/enskilt jun–aug = uppskattad (aug från
Wondr Subscription/Active exkl. gratis + registrering av familjemedl., jun–jul
interpolerat maj→aug). Ritas streckad i diagrammet. Maj-värdena var 446 / 884 / 1 330.

**Diagram:** Månadsvis statistik 2025–2026. Standardfilter: "År 2026". Y-axeln hanterar negativa nettoförändringar (familjemedlemskap minskar 2026).

**Osäker split jun–aug 2026:** Datarader med `osäker_split: true` ritas streckade
(familj/enskilt-linjerna) eftersom Count2 inte ger någon uppdelning. Vid nästa
uppdatering: om Wondr Subscription/Active får explicit familj/enskilt per månad,
ersätt de interpolerade jun/jul-värdena och ta bort `osäker_split`-flaggan.

**Trippelklick-funktion:** Klick × 3 på en stapel öppnar modal med förnamn + bokningsantal.
- **November 2025:** Hårdkodat direkt i `index.html` – ENBART förnamn (initialer borttagna 2026-05-28)
- **Övriga månader:** Laddas dynamiskt från `data/md_komplett_251226.md` (lokal fil – ej i repot)

---

## Personuppgifter och anonymisering

> **Viktigt:** Dessa regler gäller för hela projektet.

### .gitignore-regler (ClaudeCowork-roten)
```
PRIVAT-*.json       # Privata mappningsfiler (engångsinträden)
PRIVAT-*.txt        # Privata textfiler
BjerredsSaltsjobad/medlemmar/medlemsdata*           # Namnlistor från Wondr
BjerredsSaltsjobad/medlemmar/Subscription-Active-*.xlsx  # Excel-export
BjerredsSaltsjobad/medlemmar/data/                  # Hela data-mappen
```

### Vad som publicerats och vad som är lokalt

| Var? | Typ av data | Anonymisering |
|---|---|---|
| `inpasseringar/engangsintraden.html` (GitHub) | Engångsinträden 2026 | Koder B001–B185 (ingen koppling till namn i repot) |
| `inpasseringar/PRIVAT-namnmapping.json` (LOKALT) | Kod → riktigt namn | Lokal fil, aldrig i repot |
| `medlemmar/index.html` (GitHub) | November 2025 – namnlista | Enbart förnamn (initialer borttagna 2026-05-28) |
| `medlemmar/data/` (LOKALT) | Fullständig namnlista (1 252 poster) | Lokal mapp, aldrig i repot |

### Nästa steg vid ny datainläsning (engångsinträden)
1. Öppna `PRIVAT-namnmapping.json` och notera `nasta_lediga_kod` (nu B186)
2. Tilldela nya besökare koder från B186 uppåt
3. Uppdatera `PRIVAT-namnmapping.json` med de nya mappningarna och ny `nasta_lediga_kod`
4. Uppdatera `ENGANGS_RAWDATA` i `engangsintraden.html` med nya poster (bara koder, inga namn)

---

## Parallell utvecklingsmiljö

| Verktyg | Roll |
|---|---|
| **Claude Cowork** | AI-assisterad filgenerering, datavisualisering, innehållsarbete |
| **Cursor** | Kodredigering, finjustering, versionshantering (Git + GitHub) |

Cursor är kopplat till **Git och GitHub**. Filer skapas/redigeras i Cowork och committtas sedan via Cursor och publiceras på **GitHub Pages**.

---

## Regler för filer som skapas

- Alla filer ska vara **självständiga** (inga server-side beroenden, ingen byggprocess)
- Använd **CDN-länkar** (Cloudflare cdnjs eller jsDelivr) för externa bibliotek
- **GitHub Pages-kompatibelt**: inga absoluta sökvägar, inga backend-anrop
- Undvik temporära scratch-filer i projektmappen – de hamnar i Git-historiken
- Kommentarer och variabelnamn skrivs på **svenska** (engelska vid teknisk term)
- **UTF-8 alltid:** Filer med svenska tecken skapas via PowerShell (Write-verktyget förstör å/ä/ö)
- **Personuppgifter:** Inga riktiga namn i filer som går till GitHub – se avsnittet om anonymisering
- **Textkontrast – aldrig diffus text:** När ett pre- eller kodblock med ljus bakgrund skapas (t.ex. #f9f2f4, #f0fdf4) *måste* color sättas explicit till mörkt (t.ex. color:#24292e). Den globala pre-stilen är avsedd för mörk bakgrund och skapar annars osynlig text. Kontrollera alltid att kodtext syns tydligt mot vald bakgrundsfärg.
- **Kopifiler ignoreras:** Filer med `copy` eller `kopia` i filnamnet (t.ex. `index copy.html`, `data_kopia.html`) är arbetskopior och ska aldrig analyseras, sökas i eller uppdateras vid sessionsarbete. Arbeta alltid med originalfilen.

---

## Prisstrategi 2026 – Wondr-appen

Föreningen har medvetet satt ett **lägre pris för Wondr-appen (100 kr)** jämfört med övriga metoder (120 kr). Strategin är att få badare att registrera sig i Wondr-systemet.

**Flöde för engångsbadare via Wondr:**
1. Registrera sig på https://bjerredssaltsjobad.wondr.se/register
2. Välj **"Engångsinträde"**
3. Betala 100 kr – dörren öppnas direkt via appen

**Viktigt:** Om priset ändras ska det uppdateras i `inpassering/skylt.html` OCH `inpassering/skylt_eng.html`. Wondr-priset ska alltid vara lägre.

---

## Entréskylt – inpassering/skylt.html + skylt_eng.html

> **Regel:** När `skylt.html` uppdateras ska `skylt_eng.html` alltid uppdateras parallellt.

- Tre betalmetoder: **Wondr-appen** (100 kr), **SMS** (120 kr), **Swish/Kort** (120 kr)
- **Coincode-appen borttagen** (fungerar ej, borttagen 2026-05-14)
- Språkknapp uppe till höger växlar svenska/engelska
- Utskriftsrad med knappar för **A4** och **A5** – döljs vid utskrift

---

## Teknikstack – inpasseringar/index.html

- **Chart.js 4.4** (cdnjs) – linjediagram och stapeldiagram
- Eget inline Canvas-plugin `closureShading` för ombyggnadsmarkeringen (feb–jul 2025)
  och "ej komplett"-bubblan på linjediagrammet
- Eget inline Canvas-plugin `preliminaryMarks` (2026-09-07) – "Preliminärt"-etikett
  över ofullständiga staplar i kategoridiagrammet. Månaderna kommer från
  `catChartInst._prelimMonths` som `showCategoryChart()` fyller i; notisen under
  diagrammet byggs av `uppdateraPrelimNotis()`
- **Firebase Realtime Database** – live-data via `onValue()`, BASE_DATA som fallback
- Data-källeindikator i headern: grön prick "Live från Firebase" eller orange "Lokal backup"

## Diagramfärger – inpasseringar/index.html

| Kategori | Färg | Motivering |
|---|---|---|
| Restaurangen / Restaurangen/badbiljetter | Grön `#2ecc71` | Neutral |
| SMS-biljetter / SMS/Swish-biljetter | Röd `#e74c3c` | Neutral |
| Medlemmar – armband | Blå `#3498db` | Matchar de fysiska **blå** armbanden |
| Medlemmar – Wonder/Wondr | Orange `#f39c12` | Neutral |

> **Regel:** Nya kategorier läggs till i `KATEGORI_FÄRGER` med motiverad färg.

---


---

## Systemnomenklatur – Wondr (inte Wonder)

> **INSTRUKTION TILL CLAUDE:** Systemet för betalning och inpasseringsrapportering heter
> **Wondr** – stavat med litet r, utan e sist. URL: https://bjerredssaltsjobad.wondr.se/
>
> Databasenyckeln 'Membermar – Wonder' i BASE_DATA och Firebase är **historisk och felstavad**.
> Byt den inte utan att samtidigt migrera Firebase-datan – annars tappas live-data.
>
> Wondr-rapporter som används:
> | Rapport | URL |
> |---|---|
> | Inpasseringsstatistik per månad (Membermar – Wondr) | /w_report/reports/report/CheckIn/Statistics2?data%5Bgrouping%5D=month |
> | Ekonomirapport – betalda engångsbelopp (Engångsbadare – Wondr) | /w_report/reports/report/Payment/BookkeptOrderRows |

---

## Data – viktig kontext

- **2024**: Komplett helårsdata (tre kategorier: Restaurangen, SMS-biljetter, Armband)
- **2025**: Bastun stängd **mitten feb – mitten jul 2025** → 0-värden i mars–juni är korrekta
- **2025**: **Wondr** lanserades juli 2025 → ny kategori "Medlemmar – Wonder" från jul 2025
- **2026**: Armbanden fasades ut **1 februari 2026**
- **2026 april**: Alla kategorier ifyllda (2026-05-15): Restaurangen 359, SMS/Swish 913, Armband 90, Wonder 3 293

---

## Tolka inpasseringar – före och efter ombyggnaden 2025

> **INSTRUKTION TILL CLAUDE:** Läs detta avsnitt innan du skriver text eller bygger beräkningar som
> jämför inpasseringar före och efter ombyggnaden, eller som säger något om hur trångt det är i bastun.

**Vad en inpassering är (bekräftat av Kent 2026-11-12).** En inpassering är en gång genom grinden. 2024
öppnade armbandet grinden, nu öppnar Wondr-appen den (och SMS-, Swish- och restaurangbiljetter).
Samma person räknas varje gång hen kommer, även flera gånger samma dag. Det är besöken som fyller bastun,
så inpasseringar är rätt mått för belastning. Vi säger fortsatt **inpasseringar** (eller besök), aldrig
"antal personer" eller "unika besökare". Några nyckelinnehavare går inte via grinden, men antalet antas
vara ungefär detsamma 2024 och nu.

**Kapacitet.** Före: 18 badare per bastu × 2 bastuer = 36. Efter: 27 × 2 = 54 (**+50 %**). "Bastun är 50 %
större" betyder alltså högsta antal badare. Ombyggnaden: stängt mitten av februari till mitten av juli 2025,
därför är mars–juni 2025 noll i datan och sanna nollor.

**Två jämförelsebaser som ger olika procenttal, förklara alltid vilken som avses:**

| Bas | Jämförelse | Resultat |
|---|---|---|
| Samma kalendermånad (analyssidan i Bjerred-el) | aug 2024–jan 2025 mot aug 2025–jan 2026, sex månadspar | 27 807 → 30 878 = **+11,0 %** (per månad: +6,8, +3,3, +16,5, +21,4, +17,1, +2,2 %) |
| LÅT mot helåret 2024 (kortet på inpasseringssidan) | okt 2025–sep 2026 = 58 340 mot 51 712 | **+12,8 %** (föregående LÅT, sep 2025–aug 2026: 58 688 = +13,5 %) |

Båda är rimliga men mäter olika perioder. Månadsparen undviker att jämföra mot månader då badet var stängt;
LÅT ger ett helt år. Blanda inte ihop dem i samma mening. Siffrorna gäller 2026-11-12 och ändras när data kommer.

**Trängsel.** Besök per kapacitet blir ungefär 1,13 / 1,5 ≈ **0,75** (cirka 25 % lägre belastning) med LÅT mot
2024, och 1,11 / 1,5 ≈ 0,74 med månadsparen. Slutsatsen "mindre trångt" förutsätter att:
1. vistelsetiden per besök är lika lång som före (osäkert, vi har ingen mätning),
2. besöken är lika jämnt fördelade över dygn och år (årssiffran är ett medelvärde, trängsel känns vid toppar),
3. alla inpasseringar är badare (analyssidan antar detta).

**Analyssidan i Bjerred-el** ([live](https://kentlundgren.github.io/Bjerred-el/fore_och_efter_ombyggnad.html),
repot `Bjerred-el`, läst 2026-11-12) gör beläggningsberäkningen och läser inpasseringarna ur samma Firebase som
den här sidan. Dess antaganden:
- 50 % herrar / 50 % damer (två bastuer), alla inpasseringar = badare
- drifttid 14 timmar per dag (öppet 06–22 minus 2 timmars städning); **från 1 maj 2026 14,5 timmar** (07:30–22:00)
- antagen vistelsetid per besök: 1 timme som standard, justerbar. Beläggningen är proportionell mot den
- formel: `(inpasseringar/2 ÷ (timmar × dagar)) × vistelsetid ÷ (kapacitet/2) × 100`, alltså **genomsnittlig** andel
  av maxkapaciteten, inte toppbelastning
- visar bl.a. att fler besökare ändå ger lägre beläggning när kapaciteten är större, vilket är samma slutsats som ovan

**När du ändrar kategorier eller nycklar i Firebase** påverkar det även analyssidan i Bjerred-el, som läser
samma data. Där gäller live-sidan, inte en lokal kopia: en äldre lokal kopia av repot anger andra drifttimmar.

---

## Uppdatera inpasseringsdata

### Primärt (via Firebase – direkt i webbläsaren, ingen kod):
Öppna `inpasseringar/data.html` → logga in → klicka cell → skriv nytt värde → Enter.

> **OBS:** `BASE_DATA` finns i **både** `inpasseringar/index.html` och `inpasseringar/data.html`. Uppdatera alltid båda om du redigerar direkt i koden.

---

## Firebase-backend – status och konfiguration

**Status (2026-05-15): Alla 8 steg klara – i produktion ✅**

| # | Steg | Status |
|---|---|---|
| 1 | Firebase-projekt valt: "skylt" (skylt-e0c45) | ✅ |
| 2 | firebaseConfig hämtad och dokumenterad | ✅ |
| 3 | Realtime Database aktiverad (region: europe-west1) | ✅ |
| 4 | Säkerhetsregler: read=true, write=auth!=null | ✅ |
| 5 | Authentication aktiverad, användare skapade | ✅ |
| 6 | BASE_DATA migrerad (11 kategorier, 0 fel) | ✅ |
| 7 | data.html omskriven att läsa/skriva mot Firebase | ✅ |
| 8 | Testat på GitHub Pages – live-synk bekräftad | ✅ |

**Firebase Console:** https://console.firebase.google.com/project/skylt-e0c45

**Authorized domains (Firebase Authentication):**
- `localhost` – lokal testning
- `kentlundgren.github.io` – tillagd 2026-05-15

**Datastruktur i Firebase:**
```
bjerred-inpasseringar/
  data/
    2024/ { Restaurangen, SMS-biljetter, Medlemmar – armband }
    2025/ { Restaurangen/badbiljetter, SMS/Swish-biljett, Medlemmar – armband, Medlemmar – Wonder }
    2026/ { Restaurangen/badbiljetter, SMS/Swish-biljetter, Medlemmar – armband, Medlemmar – Wonder }
  senast-uppdaterad: "2026-05-15"
```

**OBS – snedstreck i kategorinamn:** `"Restaurangen/badbiljetter"` lagras som nästlade noder i Firebase. Läsfunktionen `tolkFirebaseSnapshot()` i data.html hanterar detta korrekt.

---

## Regel: Klickbara fillänkar i README.md

> **INSTRUKTION TILL CLAUDE:** När du lägger till eller uppdaterar en tabell i `README.md`
> som refererar till filer i projektet, ska filnamnen alltid vara **klickbara relativa länkar**
> – inte bara kodformaterade filnamn.
>
> **Rätt format** (klickbar på GitHub):
> ```
> | [CLAUDE.md](CLAUDE.md) | Beskrivning |
> | [inpasseringar/data.html](inpasseringar/data.html) | Beskrivning |
> ```
>
> **Fel format** (ej klickbar):
> ```
> | `CLAUDE.md` | Beskrivning |
> | CLAUDE.md   | Beskrivning |
> ```
>
> Använd alltid relativa sökvägar (fungerar på GitHub). Använd **aldrig** `computer://`-sökvägar i .md-filer.

---

## Månadsrutin – BASE_DATA/Firebase-synkronisering

> **PÅMINNELSE TILL CLAUDE:** I början av varje ny månad, påminn Kent:
>
> *"Vill du att jag kör månadssynken? Jag jämför BASE_DATA i HTML-filerna mot Firebase
> och säger till om något saknas."*
>
> **Hur:** Läs `.cursor/skills/bjerred-firebase-sync/SKILL.md` och följ alla stegen. Skriptet `manadssynk.py` i samma mapp
> jämför och uppdaterar, så inga värden skrivs in för hand.
>
> **Filer som berörs:** `inpasseringar/data.html`, `inpasseringar/index.html` (BASE_DATA måste vara
> identisk i båda) och `inpasseringar/data.md`

---

## Bjuda in nya användare till data.html

1. Firebase Console → Authentication → Users → **Add user** (e-post + tillfälligt lösenord)
2. Öppna `inpasseringar/data.html` → klicka **✉ Bjud in** (nedre vänster) → fyll i uppgifter → kopiera text → skicka via mail

### Aktiva användare (2026-05-15)

| Användare | Roll |
|---|---|
| `lundgren.kent@gmail.com` | Administratör |
| `bjorn.syren1@gmail.com` | Björn Syren – inpasseringsansvarig |