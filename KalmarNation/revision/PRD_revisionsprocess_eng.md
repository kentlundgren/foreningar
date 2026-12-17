# PRD: a reusable process for the lay audit of Kalmar Nation

*Version 0.7, 17 December 2026. Draft. [På svenska](PRD_revisionsprocess.md).*

## 1. Background

The audit of the 2025 financial year was carried out in spring 2026 and closed after the nation meeting on 27 May. What was reviewed is documented in [revision2025_eng.html](revision2025_eng.html), and the ten steps in [generellt_eng.html](generellt_eng.html).

How the work around the review was organised is not written down in one place: who hands over what, by when, and where it is stored. The nations in Lund get a new finance officer (PQe) every year, so each new PQe needs to see how it was done the year before.

The 2025 collaboration worked well on the whole. What was missing was a fixed description of the process and its parts, which was built up along the way. It is now being reused.

## 2. Goal

An audit process that can be used year after year. Whatever applies to one particular year is kept separate.

## 3. Preconditions (decided)

1. **Ten steps.** The audit has ten numbered steps in the same order every year. Improvements are added as sub-items within the steps.
2. **Open material.** Supporting documents are public, so that the auditor and the PQe can link to how things were done in earlier years. Information that should not be public is removed or redacted before a file is added.
3. **Two languages.** Structure, process descriptions and pages exist in both Swedish and English, this year and in the future. Both versions are changed at the same time.
4. **Replies to the PQe.** Before a reply, the AI tool drafts three alternatives and recommends one. The auditor chooses and sends it.
5. **Kick-off meeting.** The auditor and the PQe meet in January, before the annual accounts are prepared.
6. **A soft tone on the pages.** Our planning and internal instructions are not linked or mentioned. Readers who want to understand the process are referred to the guide.
7. **Vagueness about people.** Roles are used. If initials are needed, they are not explained.
8. **Colours.** Orange means warning and is used only once something is unclear. The word "wrong" is avoided. The list of vouchers is purple.

**From the [statutes](Kalmar+Nations+stadgar+HT25-1.pdf)** (in Swedish)

| § | Content |
|---|---|
| 35 | the annual report and the audit report are presented at a nation meeting within six months, that is by 30 June |
| 79 | two auditors should be elected at the December meeting |
| 81 | the accounts and discharge from liability are dealt with at the spring term nation meeting |
| 83 | the auditors review the administration and accounts of the senior board (seniorskollegiet) and the house board (husstyrelsen), and donations managed by the nation |
| 84 | the accounts must reach the auditors at least three weeks before that meeting |

## 4. Scope

**Included**

- The phases from kick-off to lessons learned, with responsibilities and approximate timing.
- The supporting documents: what is requested, which version, where it is stored and what is redacted.
- Questions, answers and corrections between the auditor and the PQe.
- How the process is handed on to the next year and to a new PQe.

**Not included**

- New audit methodology. The ten steps and [CLAUDE.md](CLAUDE.md) still apply.
- Moving published pages, since their links have been shared.

## 5. Phases (proposal)

| Phase | Approximately | Content | Done when |
|---|---|---|---|
| 1. Kick-off | December–January | contact, meeting in January, list of documents | the PQe has the list and a timetable |
| 2. Documents | after New Year | annual accounts, reports, list of vouchers, bank statement of holdings | everything is redacted and dated in the year's folder |
| 3. Review | early in the year | the ten steps, questions and corrections | no open questions that affect the result |
| 4. Closing | spring | audit report and signing | the report is signed |
| 5. Afterwards | after the nation meeting | lessons and open items for next year | the items are on next year's page |

## 6. Steps, folders and redaction

**Sub-items to add** (proposal):

| Step | Addition |
|---|---|
| 1. Preconditions and risk assessment | check that documents are complete and of the same version |
| 2. Bank reconciliation | securities: sales (account 8220) and market value |
| 3. Result and equity | late manual year-end entries, value of inventory |
| 5. Sample testing | salaries, contributions and taxes |

**Folders** (proposal): from 2026 each year folder has `underlag/` (documents), `verifikat/` (vouchers) and `underlag/old/`. Files for 2025 stay where they are.

**Redaction** (proposal):

| Information | Handling |
|---|---|
| personal identity numbers, private individuals' bank accounts, signatures | always removed |
| private individuals' names, phone numbers and email addresses | replaced by role |
| organisations and suppliers | kept |

Redaction is done so that the text cannot be copied from underneath the black box. A file that has already been published remains in the git history even after it has been replaced.

**The guide** gives Visma eEkonomi as its example, while Kalmar Nation uses Fortnox.

## 7. What applies to 2026 only

Open items from 2025 are listed on [revision2026_eng.html](revision2026_eng.html). The PRD does not repeat them.

## 8. Open questions

Asked in the reply to the PQe:

1. When is the spring term nation meeting in 2027? It sets the latest date for handing over the accounts.

Can wait:

2. Does the audit cover the house board and the donations (§ 83), and is there a second auditor (§ 79)?
3. How should already published documents be redacted, and should the git history be cleaned? This also applies to names in files already published.
4. How should documents be handed over and versions named?
5. Should the process be a page of its own or part of the guide?

## 9. SPEC.md

Not needed yet. The question returns if redaction or document checks are to be automated with a script.
