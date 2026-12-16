# CLAUDE.md – Generella regler för alla projekt (Kent Lundgren)

Dessa regler gäller i **alla projekt** under denna mapp och dess undermappar.
Projektspecifika CLAUDE.md-filer kan lägga till eller precisera regler, men dessa generella regler gäller alltid.

---

## Ändringslogg

| Datum | Vad uppdaterades |
|---|---|
| 2026-04-20 | Fil skapad med generella regler: klickbara länkar, Harvardformat, fråga vid oklarheter, kodkommentarer, versionshantering. |
| 2026-04-20 | Regel tillagd: klargör alltid vilken CLAUDE.md-fil som uppdateras. |
| 2026-04-20 | Regel tillagd: skapa alltid README.md med live-länk när nytt projekt/index.html skapas. |
| 2026-04-20 | Regel tillagd: GitHub-länken i sidfoten ska alltid peka på projektets specifika mapp i repot. |
| 2026-04-20 | Regel uppdaterad: GitHub-knappen ska använda rgba() på bakgrunden, inte opacity på hela elementet (fungerar annars inte mot mörk sidfot). |
| 2026-04-20 | Regel tillagd: Kent hanterar alltid git commit och push till GitHub själv – Claude ska aldrig committa eller pusha utan explicit uppmaning. |
| 2026-05-11 | Regel tillagd: Claude ska alltid kontrollera att Kent befinner sig i rätt projekt och rätt mapp innan CLAUDE.md eller projektfiler uppdateras. |
| 2026-11-11 | Nytt avsnitt: hörnparet `{ } GitHub` (vänster) + `</> teknik` (höger, modal) ska finnas på varje ny .html-fil. |
| 2026-12-16 | Ny regel: kontrollera vid varje sessionsstart att arbetet sker i Kents lokala mapp, inte i en molnkopia. |

---

## Sessionsstart – arbeta alltid i Kents lokala mapp, aldrig i molnet

> **INSTRUKTION TILL CLAUDE:** I början av varje session, innan något ändras:
> - Visa sökvägen du arbetar i och repots git-remote, och be Kent bekräfta att det är rätt mapp. Vänta på svaret.
> - Når du bara en molnkopia eller en tillfällig klon: stoppa och säg det.
> - Klona aldrig och lägg aldrig till repon i molnet på eget initiativ.
> - Ändra aldrig en molnkopia som om den vore Kents riktiga filer.
>
> Kents mappar för de här projekten ligger under `C:\Users\kentl\OneDrive\AI\Claude\foreningar\`.

---

## Två CLAUDE.md-filer – klargör alltid vilken som uppdateras

> **INSTRUKTION TILL CLAUDE:** Du är medveten om att det finns två nivåer av CLAUDE.md-filer: en generell fil i `ClaudeCowork`-mappen och en projektspecifik fil i varje projektmapp. När du föreslår en uppdatering av CLAUDE.md, eller när Kent vill uppdatera en, ska det alltid klargöras vilken av filerna som lämpligen uppdateras – och varför.

---

## Klickbara fillänkar i chatten

> **INSTRUKTION TILL CLAUDE:** När du refererar till en fil i ett chattsvar ska du alltid inkludera en klickbar länk till filen. Använd formatet `[filnamn](computer://sökväg/till/fil)`. Länkar fungerar i chatten men inte i markdown-visaren – lägg därför aldrig in computer://-länkar i .md-filer.

---

## Versionshantering – tydliggör senaste version

> **INSTRUKTION TILL CLAUDE:** När ett projekt innehåller flera versioner av ett dokument (t.ex. när en grupp eller Kent själv arbetar med olika utkast) ska du alltid:
> - Hålla reda på vilken version som är den **senaste och mest aktuella**.
> - I början av varje ny session påminna om vilken version som är senast, och fråga om det tillkommit en nyare.
> - I projektets CLAUDE.md markera senaste versionen med **SENASTE** i statustabellen, och äldre versioner med **Ersatt**.
> - När en ny version skapas: uppdatera CLAUDE.md direkt med filnamn, datum och kort beskrivning av vad som är nytt.

---

## Källhänvisningar i Harvardformat

> **INSTRUKTION TILL CLAUDE:** Ange alltid källor i Harvardformat. Exempel:
> `Naturvårdsverket (2023) *Titel*. Tillgänglig: https://... [åååå-mm-dd]`
> Kontrollera att länkarna fungerar och leder till rätt källa innan de anges.

---

## Fråga vid oklarheter

> **INSTRUKTION TILL CLAUDE:** Om något i en uppgift är oklart – fråga Kent innan arbetet påbörjas. Ställ aldrig mer än en fråga åt gången. Det är bättre att fråga en gång för mycket än att producera fel sak.

---

## README.md med live-länk – alltid när nytt projekt skapas

> **INSTRUKTION TILL CLAUDE:** När ett nytt projekt skapas – d.v.s. när en ny
> `index.html` (eller motsvarande startsida) skapas i en ny projektmapp – ska
> en `README.md` alltid skapas i samma mapp. README-filen ska alltid innehålla:
>
> 1. **En tydlig länk till live-sidan på GitHub Pages** – så att det alltid
>    är lätt att hitta den publicerade sidan direkt från repot.
>    Länkformat: `**https://kentlundgren.github.io/[sökväg]/**`
> 2. En kort beskrivning av vad projektet gör.
> 3. En tabell över projektets filer med kortfattade beskrivningar.
>
> Syftet är att det alltid ska vara lätt att navigera från GitHub-repot till
> live-sidan och tillbaka – utan att behöva leta i kod eller inställningar.
>
> Om GitHub Pages-URL:n inte är känd vid projektstarten: fråga Kent, eller
> skriv in en platshållare och påminn om att den ska fyllas i.

---

## Hörnparet – GitHub nere till vänster och teknik-modal nere till höger, på varje ny .html-fil

> **INSTRUKTION TILL CLAUDE:** Varje ny `.html`-fil och varje ny projektmapp med en
> startsida ska från start ha **båda** hörnknapparna, utan att Kent behöver be om det:
> - nedre **vänster:** `{ } GitHub`, länk till projektmappen (beskrivs nedan)
> - nedre **höger:** `</> teknik`, knapp som öppnar en modal om sidans egen uppbyggnad
>   (delarna "Tekniken" och "Metoden", bara sådant som är sant för just den sidan)
>
> Det gäller även sidor som bara är innehåll, och när en befintlig sida som saknar
> paret ändras: lägg då till det som saknas. Kopiera CSS, HTML och JavaScript från
> `BjerredsSaltsjobad/index.html` eller `AI-teknik/Presentationer/10/`. Detaljer:
> regel 6 i skillen `kent-bygg-sidor`.

---

## GitHub-länk – alltid projektspecifik, fixerad nere till vänster

> **INSTRUKTION TILL CLAUDE:** Alla webbsidor ska ha en diskret GitHub-länk
> som är **fixerad i nedre vänstra hörnet** på sidan – inte inuti `<footer>`.
> (Den ska alltid följas av teknik-knappen nere till höger, se avsnittet ovan.)
>
> **Placering och HTML** (placeras precis före `</body>`, efter `<script>`-taggar):
> ```html
> <a class="github-link"
>    href="https://github.com/kentlundgren/[repo]/tree/main/[projektmapp]"
>    target="_blank" rel="noopener"
>    aria-label="Visa källkod på GitHub">
>   { } GitHub
> </a>
> ```
>
> **CSS** (läggs till i projektets `styles.css`):
> ```css
> .github-link {
>   position: fixed; bottom: 1rem; left: 1rem;
>   display: inline-flex; align-items: center; gap: 0.3rem;
>   font-size: 0.75rem; font-weight: 600;
>   color: var(--color-primary);
>   background: rgba(255, 255, 255, 0.82);  /* rgba, INTE opacity på hela elementet */
>   border: 1px solid var(--color-border); border-radius: 6px;
>   padding: 0.3rem 0.65rem; text-decoration: none;
>   transition: background 0.15s, box-shadow 0.15s; z-index: 50;
> }
> .github-link:hover { background: #ffffff; box-shadow: 0 2px 8px rgba(0,0,0,0.15); text-decoration: none; }
> ```
> *(Anpassa CSS-variabelnamnen till projektets egna variabler om de heter annorlunda.)*
>
> **⚠ Använd INTE `opacity` på hela elementet.** `opacity` gör hela knappen
> halvtransparent – bakgrund, text och kant – och mot en mörk sidfot lyser
> bakgrundsfärgen igenom så att knappen ser ut som vanlig länktext. Använd
> istället `rgba()` på `background` så är bakgrunden alltid täckande och
> knappen ser likadan ut oavsett underliggande färg.
>
> **URL-format:** `https://github.com/kentlundgren/[repo]/tree/main/[projektmapp]`
>
> **Exempel:**
> - Revision → `https://github.com/kentlundgren/foreningar/tree/main/Revision`
> - KalmarNation → `https://github.com/kentlundgren/foreningar/tree/main/KalmarNation`
>
> **Länktext:** alltid `{ } GitHub`
>
> **Varför:** En besökare ska hamna direkt i projektmappen – inte på profilsidan.
> Knappen syns alltid oavsett scrollläge. Konventionen är densamma på alla sidor
> så att man känner igen sig oavsett vilket projekt man besöker.

---

## Git – Kent hanterar commit och push själv

> **INSTRUKTION TILL CLAUDE:** Kent sköter alltid `git commit` och `git push` till GitHub på egen hand, om inte annat uttryckligen sägs. Claude ska **aldrig** committa eller pusha kod utan att Kent explicit ber om det. När kod är klar och redo att laddas upp påminner Claude kort om att filerna kan committats och pushas – men utför det inte själv.

---

## Månadsrapport

Skriver Kent nyckelordet **månadsrapport** (eventuellt med månad), eller frågar "vad har jag gjort den här månaden?": läs skillen [kent-manadsrapport](https://github.com/kentlundgren/AI-teknik/blob/main/.claude/skills/kent-manadsrapport/SKILL.md) och följ den. Den räknar projekt över alla Kents repon och kräver att du kan köra Python och Git på hans dator. Färdiga rapporter finns i [Manadsrapport/](https://github.com/kentlundgren/AI-teknik/blob/main/Manadsrapport/README.md). Lokalt ligger skillen i `C:\Users\kentl\OneDrive\AI\AI-teknik\.claude\skills\kent-manadsrapport`. Committa och pusha inte på eget initiativ.

## Kodkommentarer

> **INSTRUKTION TILL CLAUDE:** När du skriver kod (HTML, JavaScript, CSS, Python eller annat) ska du alltid kommentera koden i detalj – förklara vad varje avsnitt gör och varför. Kommentarerna ska vara tillräckligt utförliga för att Kent ska kunna förstå och underhålla koden utan att behöva fråga.
