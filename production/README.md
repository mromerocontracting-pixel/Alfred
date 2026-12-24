# Production Tracking: One Set of Fields for Paper, CRM, and Agents

The office currently writes jobs on a paper sheet and is starting to enter them in the new CRM. During the switch, **all three places use the same fields, in the same order, with the same names**:

1. **Paper:** `Daily_Crew_Sheet.md` (print it). Its columns are the fields below.
2. **CRM:** when setting up the CRM, create these as job/deal fields with these exact names and choices.
3. **Agent:** `production-scheduler` keeps `schedule.csv` with the same columns and reads CRM exports once they exist.

Keeping the fields identical means moving off paper is retyping, not redesigning, and the agent can read either source.

## Fields
| # | Field | Format / allowed values | Why it matters |
|---|---|---|---|
| 1 | Job ID | `YYYY-NNN` (e.g. 2027-014) | One ID across paper, CRM, takeoffs, invoices |
| 2 | Address | Street, City | Matches takeoff file names |
| 3 | Client / GC | Name | |
| 4 | Job type | Re-roof · New construction · Repair · Inspection · Coating · Sheet metal | |
| 5 | System | Preset IDs (e.g. C1+T1, F3/L5, S1+U-S1, R1) | Ties back to the takeoff |
| 6 | Size | SQ (or LF/EA for repairs) | Crew-days and dumpster sizing |
| 7 | Contract value | $ | Backlog; not shown on the crew printout |
| 8 | Stage | Sold · Permit submitted · Permit issued · Materials ordered · Scheduled · In progress · Dry-in done · Final inspection · Punch list · Complete · Invoiced · Paid | One value at a time |
| 9 | Permit # / status | Number · Submitted / Issued / Corrections / Expired | **No start without "Issued"** |
| 10 | NOA package | Ready / Missing items | From permit-noa-coordinator |
| 11 | Materials | Supplier · PO/quote # · order date · delivery date | No start without a delivery date |
| 12 | Dumpster | Size · drop date · pull date | |
| 13 | Crew lead | Name | |
| 14 | Crew size | Number | |
| 15 | Start date | Date | |
| 16 | Est. crew-days | Number | |
| 17 | Inspections | Type · date requested · date passed / failed | Inspection types per the permit card |
| 18 | Weather / holds | Rain day, hold reason, date | |
| 19 | Change orders | CO # · $ · signed Y/N | |
| 20 | Notes | Free text | |
| 21 | Updated by / date | Initials · date | Shows which copy is newest |

## Weekly flow
- **Daily:** office updates the paper sheet (and the CRM when ready). Photograph the sheet at end of day and drop the photo in `production/sheets/YYYY-MM-DD.jpg`, or paste the CRM export into `production/exports/`.
- **Monday 7:43 AM ET (scheduled):** ops-job-board rebuilds the job board, reading `schedule.csv` along with the estimating files.
- **Before each production meeting:** ask `production-scheduler` for the 2-week lookahead.
