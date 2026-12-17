# PRD: återanvändbar process för lekmannarevisionen av Kalmar Nation

*Version 0.2, 2026-12-17. Utkast, frågorna i avsnitt 6 är inte besvarade.*

## 1. Bakgrund

Revisionen av räkenskapsåret 2025 gjordes våren 2026 och avslutades efter nationsmötet 27 maj. Granskningens innehåll finns dokumenterat i [revision2025.html](revision2025.html) och de tio stegen i [generellt.html](generellt.html).

Hur arbetet gick till runt granskningen finns däremot inte samlat: vem som lämnar vad, när det ska vara klart och var det sparas. I december 2026 har PQe hört av sig om bokslutet för 2026, och det är ett bra läge att bestämma processen.

## 2. Mål

En process för revisionen som går att använda år efter år. Det som bara gäller ett visst år ligger för sig.

## 3. Omfattning

**Ingår**

- Faserna från uppstart till lärdomar, med ansvar och ungefärliga tider.
- Underlagen: vad som begärs, i vilken version och var det sparas.
- Frågor, svar och rättelser mellan revisor och PQe.
- Hur processen förs vidare till nästa år och till en ny PQe.

**Ingår inte**

- Ny revisionsmetodik. De tio stegen och [CLAUDE.md](CLAUDE.md) gäller.
- Ändringar av redan publicerade sidor för 2025.

## 4. Faser (förslag)

| Fas | Ungefär när | Innehåll | Klar när |
|---|---|---|---|
| 1. Uppstart | december–januari | kontakt, eventuellt möte, lista över underlag | PQe har listan och en tidplan |
| 2. Underlag | efter årsskiftet | bokslut, rapporter, verifikationslista, engagemangssammanställning | allt finns i årets mapp med datum |
| 3. Granskning | början av året | de tio stegen, frågor och rättelser | inga öppna frågor som påverkar resultatet |
| 4. Avslut | våren | revisionsberättelse och signering | berättelsen är undertecknad |
| 5. Efteråt | efter nationsmötet | lärdomar och öppna punkter till nästa år | punkterna står på nästa års sida |

## 4a. Utgångspunkt och förslag (inte beslutat)

Utgångspunkten är guiden [generellt.html](generellt.html) och sidmallen för [2026](revision2026.html). Förslaget är att behålla det som gör åren jämförbara och förbättra innehållet inuti.

**Stegen.** Tio numrerade steg i samma ordning, med nya delmoment där 2025 visade att något saknades:

| Steg | Tillägg |
|---|---|
| 1. Förutsättningar och riskbedömning | kontroll att underlagen är kompletta och av samma version |
| 2. Bankavstämning | värdepapper: försäljningar (konto 8220) och marknadsvärde |
| 3. Resultat och eget kapital | sena manuella bokslutsverifikationer, lagrets värde |
| 5. Stickprov | löner, avgifter och skatter |

Ändras antalet eller ordningen behöver även [CLAUDE.md](CLAUDE.md) ändras, som i dag kräver exakt tio steg.

**Mappar.** Från 2026 har varje år `underlag/`, `verifikat/` och `underlag/old/` i sin årsmapp. Filer för 2025 och publicerade sidor flyttas inte.

**Guiden.** Den nämner Visma eEkonomi som exempel, medan Kalmar Nation använder Fortnox.

## 5. Det som bara gäller 2026

Öppna punkter från 2025 finns på [revision2026.html](revision2026.html), bland annat vinstdispositionen, äldre fordringar och de negativa saldona på fordringskonton. PRD:n upprepar dem inte.

## 6. Öppna frågor

1. Vad ska processen göra bättre än förra året, och ska stegen vara kvar som tio?
2. Ska det hållas ett uppstartsmöte, och vad ska det leda till?
3. Vilka datum styr (stadgarna, nationsmötet)?
4. Hur ska underlag lämnas över och versioner namnges? Vad får ligga i ett publikt repo?
5. Vem mer än revisorn ska kunna använda processen?
6. Vilken form ska resultatet ha: en checklista, en sida eller båda?

## 7. SPEC.md

Inte aktuellt än. Frågan tas upp igen om processen ska automatiseras, till exempel med ett skript som kontrollerar underlagen.
