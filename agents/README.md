# Alfred Agent Team — M. Romero's Roofing & Inspections

Eleven specialist agents live in `.claude/agents/`. Claude Code picks the right one from your request, or you can name it ("blueprint-reader, take this plan set"). They all read the same standards, so every estimate, proposal, and report comes out consistent.

## The bid pipeline (estimating → proposal)
```
Plan set / EagleView / site measure
        │
  blueprint-reader ──► Job Input Sheet + Critical Missing Data
        │
  hvhz-estimator ───► Takeoff (RevN)        supplier-quote-manager ◄─ TBD prices, tapered ISO, tile, coping
        │                                        │
  takeoff-qa ───────► PASS / FIXES / FAIL ◄──────┘
        │
  proposal-writer ──► Proposal DRAFT (Marc sets price, sends)
        │
  permit-noa-coordinator ─► Permit package checklist for the permit runner
```
Service side: **inspection-repair** → hvhz-estimator (materials) → proposal-writer.

## Roster
| Agent | Use it for | Writes to |
|---|---|---|
| blueprint-reader | Plan intake, scale check, inputs with sheet refs | `takeoffs/*_Roof_Areas.md` |
| hvhz-estimator | Material takeoffs and revisions, repairs | `takeoffs/` |
| takeoff-qa | Independent check before pricing/sending (read-only) | report only |
| proposal-writer | Proposals, add-ons, change orders | `proposals/` |
| supplier-quote-manager | Quote requests, quote log, expiry & price drift | `takeoffs/*_Quote_Request.md`, `agents/quote_log.md` |
| permit-noa-coordinator | Permit/NOA package, NOA fit and expiry | `takeoffs/*_Permit_Package.md` |
| inspection-repair | Inspections, leak calls, R1–R14 scopes, 25% rule | `inspections/` |
| ops-job-board | What's open, blockers, stale jobs, next actions | `agents/job_board.md` |
| production-scheduler | Crew schedule, 2-week lookahead, start-readiness, paper sheet/CRM → schedule | `production/schedule.csv`, `production/lookahead.md` |
| standards-keeper | Settle open items, log corrections, run evals | handoff prompt, `agents/lessons_learned.md`, `agents/evals/` |
| code-product-watch | FBC/NOA/manufacturer changes, with sources | `agents/watch_log.md` |

## How the agents stay trained and current
1. **One source of truth:** `Estimator Setup/HVHZ_Estimator_Handoff_Prompt.md`. No agent keeps its own copy of the presets.
2. **Corrections become rules:** tell any agent "that's wrong, it should be X". Then ask standards-keeper to log it in `lessons_learned.md`, and every agent applies it from then on.
3. **Tests catch drift:** `agents/evals/cases.md` holds known-answer cases from real jobs. Run them after every standards change.
4. **Rhythm:**
   | When | Ask for |
   |---|---|
   | Monday 7:43 AM ET (scheduled) | ops-job-board + supplier-quote-manager (expiring quotes) + production-scheduler lookahead |
   | Every takeoff | takeoff-qa before pricing |
   | When Marc decides something | standards-keeper |
   | Monthly | code-product-watch, standards-keeper consistency sweep + evals |
   These can run on a schedule (ask: "schedule the Monday job board").

## Back office: built-in skills, no custom agents needed
These are already available as skills in this workspace. Connect the system each one needs:
| Need | Skill | Needs connected |
|---|---|---|
| Who owes us / collections | `small-business:invoice-chase` | QuickBooks (or ledger) |
| Bills, supplier invoices, POs | `small-business:ap-processor` | QuickBooks + email |
| Cash flow, payroll runway | `small-business:cash-flow-snapshot` | QuickBooks |
| Month-end close | `small-business:close-month` | QuickBooks |
| Daily/weekly business snapshot | `small-business:business-pulse`, `monday-brief` | Ledger, CRM, calendar, email |
| Leads, follow-ups, CRM hygiene | `small-business:speed-to-lead`, `crm-autopilot`, `lead-triage` | CRM (HubSpot) or a sheet |
| Reviews / reputation | `small-business:review-reputation` | Google Business |
| Hiring crews/estimators | `small-business:job-post-builder`, `hiring-screener` | Email, calendar |
| Contracts / GC subcontracts | `small-business:contract-review` | — |
| Turn a repeat task into an agent | `small-business:build-agent` | — |

## Known gaps (to reach full-company coverage)
- **Production:** `production-scheduler` + `production/` set up 12/24/2026 (paper sheet → CRM, same fields). Needs the CRM name to read its exports directly.
- **No job costing (estimate vs. actual).** This is the biggest margin lever at $10M. Need QuickBooks/job-cost exports.
- **No price book beyond Solano Prado.** supplier-quote-manager can build one from invoices if given AP access.
- **No safety/OSHA/insurance tracking** (COIs, license renewals CCC044016, crew certifications).
- **Preset Library file** (`HVHZ_Takeoff_Preset_Library.md`) still not in the repo.
