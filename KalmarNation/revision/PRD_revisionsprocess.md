# PRD: återanvändbar process för lekmannarevisionen av Kalmar Nation

*Version 0.7, 2026-12-17. Utkast. [In English](PRD_revisionsprocess_eng.md).*

## 1. Bakgrund

Revisionen av räkenskapsåret 2025 gjordes våren 2026 och avslutades efter nationsmötet 27 maj. Granskningens innehåll finns i [revision2025.html](revision2025.html) och de tio stegen i [generellt.html](generellt.html).

Hur arbetet gick till runt granskningen finns däremot inte samlat: vem som lämnar vad, när det ska vara klart och var det sparas. Nationerna i Lund byter ekonomiansvarig varje år, så varje ny PQe behöver kunna se hur det gick till förra året.

Samarbetet 2025 fungerade i stort bra. Det som saknades var en fast beskrivning av processen och dess moment, och den byggdes upp under arbetets gång. Den återanvänds nu.

## 2. Mål

En process för revisionen som går att använda år efter år. Det som bara gäller ett visst år ligger för sig.

## 3. Förutsättningar (beslutade)

1. **Tio steg.** Granskningen har tio numrerade steg i samma ordning varje år. Förbättringar görs som delmoment inuti stegen.
2. **Öppet material.** Underlagen är publika, så att revisor och PQe kan länka till hur det gick till tidigare år. Uppgifter som inte bör vara offentliga tas bort eller maskeras innan filen läggs in.
3. **Två språk.** Struktur, processbeskrivningar och sidor finns på svenska och engelska, i år och framåt. De två versionerna ändras samtidigt.
4. **Svar till PQe.** Inför ett svar tar AI-verktyget fram tre alternativ och förordar ett. Revisorn väljer och skickar själv.
5. **Uppstartsmöte.** Revisorn och PQe ses i januari, före bokslutet.
6. **Mjuk ton på sidorna.** Vår planering och interna instruktioner länkas inte och nämns inte. Den som vill förstå processen hänvisas till guiden.
7. **Vaghet om personer.** Roller används. Behövs initialer förklaras de inte.
8. **Färger.** Orange betyder varning och används först när något är oklart. Ordet "fel" undviks. Verifikationslistan är lila.

**Ur [stadgarna](Kalmar+Nations+stadgar+HT25-1.pdf)**

| § | Innehåll |
|---|---|
| 35 | årsredovisning och revisionsberättelse läggs fram på nationsmöte inom sex månader, alltså senast 30 juni |
| 79 | två revisorer bör väljas på decembermötet |
| 81 | bokslut och ansvarsfrihet behandlas på vårterminens nationsmöte |
| 83 | revisorerna granskar seniorskollegiets och husstyrelsens förvaltning och räkenskaper samt donationer som nationen förvaltar |
| 84 | boksluten ska vara revisorerna tillhanda senast tre veckor före det mötet |

## 4. Omfattning

**Ingår**

- Faserna från uppstart till lärdomar, med ansvar och ungefärliga tider.
- Underlagen: vad som begärs, i vilken version, var det sparas och vad som maskeras.
- Frågor, svar och rättelser mellan revisor och PQe.
- Hur processen förs vidare till nästa år och till en ny PQe.

**Ingår inte**

- Ny revisionsmetodik. De tio stegen och [CLAUDE.md](CLAUDE.md) gäller.
- Flytt av publicerade sidor, eftersom länkarna är delade.

## 5. Faser (förslag)

| Fas | Ungefär när | Innehåll | Klar när |
|---|---|---|---|
| 1. Uppstart | december–januari | kontakt, möte i januari, lista över underlag | PQe har listan och en tidplan |
| 2. Underlag | efter årsskiftet | bokslut, rapporter, verifikationslista, engagemangssammanställning | allt är maskerat och finns i årets mapp med datum |
| 3. Granskning | början av året | de tio stegen, frågor och rättelser | inga öppna frågor som påverkar resultatet |
| 4. Avslut | våren | revisionsberättelse och signering | berättelsen är undertecknad |
| 5. Efteråt | efter nationsmötet | lärdomar och öppna punkter till nästa år | punkterna står på nästa års sida |

## 6. Steg, mappar och maskering

**Delmoment att lägga till** (förslag):

| Steg | Tillägg |
|---|---|
| 1. Förutsättningar och riskbedömning | kontroll att underlagen är kompletta och av samma version |
| 2. Bankavstämning | värdepapper: försäljningar (konto 8220) och marknadsvärde |
| 3. Resultat och eget kapital | sena manuella bokslutsverifikationer, lagrets värde |
| 5. Stickprov | löner, avgifter och skatter |

**Mappar** (förslag): från 2026 har varje årsmapp `underlag/`, `verifikat/` och `underlag/old/`. Filer för 2025 ligger kvar.

**Maskering** (förslag):

| Uppgift | Hantering |
|---|---|
| personnummer, bankkonton för privatpersoner, namnteckningar | tas alltid bort |
| privatpersoners namn, telefonnummer och e-postadresser | ersätts med roll |
| organisationer och leverantörer | står kvar |

Maskeringen görs så att texten inte går att kopiera fram under den svarta rutan. En fil som redan är publicerad finns kvar i git-historiken även efter att den bytts ut.

**Guiden** nämner Visma eEkonomi som exempel, medan Kalmar Nation använder Fortnox.

## 7. Det som bara gäller 2026

Öppna punkter från 2025 finns på [revision2026.html](revision2026.html). PRD:n upprepar dem inte.

## 8. Öppna frågor

Frågas i svaret till PQe:

1. När hålls vårterminens nationsmöte 2027? Det styr när bokslutet senast ska lämnas.

Kan vänta:

2. Omfattar granskningen husstyrelsen och donationerna (§ 83), och finns det en andra revisor (§ 79)?
3. Hur ska redan publicerade underlag maskeras, och ska git-historiken rensas? Det gäller även namn i redan publicerade filer.
4. Hur ska underlag lämnas över och versioner namnges?
5. Ska processen bli en egen sida eller en del av guiden?

## 9. SPEC.md

Inte aktuellt än. Frågan tas upp igen om maskeringen eller kontrollen av underlag ska automatiseras med ett skript.
