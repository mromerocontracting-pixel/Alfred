# Master Takeoff Template (material cost)

**File:** `templates/Master_Takeoff_Template.xlsx`. It is the only takeoff format, for every re-roof, new construction, steep-slope and low-slope job (adopted 11/30/2026).
It replaces the separate layouts used on Riviera Dr (8-column, no prices), 9730 E Indigo (7-column priced) and 769 NE 74th (xlsx).

## Per job
1. Copy the template to `takeoffs/xlsx/YYYY-MM-DD_<job>_Takeoff_Rev0.xlsx`. Save a new Rev file for each change; never overwrite a sent revision.
2. **Job Info**: fill in the header, wind data, deck, presets (e.g. `C2` + `T2`, or `L5` + `F3`), waste % and measurements.
   - Takeoff rows tagged with those presets switch on by themselves.
   - Blank permit data shows under **Critical Missing Data**.
3. **Takeoff**: review the active rows, then fill in Location/Zone, the Factor (rows, layers, hand counts) and any Override Qty.
   - Type `N` to drop a row. Type `ALT` to price it as an add alternate.
4. **Price Book**: refresh Unit Cost and Price Source/Date from the newest invoice.
   - Prices live only here. Every job pulls from this tab, so a price is entered once.
5. **Summary**: shows totals by section, tax, alternates and readiness checks.
   - Don't send a number while "TBD" lines exist, unless they are listed as exclusions.

## Tabs
| Tab | Holds |
|---|---|
| README | Steps, color legend, math |
| Job Info | Header, wind/deck data, presets, waste classes, measurements, NOA table, Critical Missing Data, active preset tags |
| Takeoff | One line list in 12 fixed sections plus a section for job-specific additions |
| Summary | Required report (slope, SF/SQ, drip edge, L-flash, hip & ridge, valley, rake, penetrations), cost by section, subtotal, tax, total, alternates, readiness checks |
| Price Book | Key, product/SKU, order unit, coverage per unit, unit cost, price source/date, waste class, taxable, HVHZ note |

## Fixed sections (same order on every job)
1. Tear-off, Deck & Prep
2. Insulation & Cover Board
3. Underlayment / Base & Ply Sheets
4. Field Covering
5. Hip, Ridge, Rake & Trim
6. Flashing & Edge Metal
7. Penetrations & Drainage
8. Fasteners, Adhesives & Sealants
9. Accessories & Ventilation
10. Consumables & Tools
11. Sub-Quotes & Lump Sums
12. Disposal & Permit (non-taxable)
13. Job-specific additions

## Row math
Net = Basis Qty × Factor → Gross = Net × (1 + Waste %) → Calc Order = ROUNDUP(Gross ÷ Coverage per Unit) → Final = Override if typed, else Calc → Ext = Final × Unit Cost.

Waste comes from the row's class, using the rates set on Job Info:

| Class | Rate |
|---|---|
| FIELD | Base + tile/metal cut buffer |
| STEEP | Base |
| MEMBRANE | 10% |
| ADHESIVE | 5% |
| EDGE | 10% |
| NONE | 0% |

## Automatic preset tags
Besides the preset IDs, rows can carry these tags:

| Tag | Turns on when |
|---|---|
| `ALL` | Always |
| `STEEP` | A steep covering is picked |
| `LOW` | A low-slope assembly or covering is picked |
| `TILE` | C1, C2 or C3 is picked |
| `REROOF` | Job type is Re-roof |
| `CONC` | Deck type contains "concrete" |
| `RENAIL` | Re-roof with a steep covering on a non-concrete deck |

A row with no tag (alternates such as StrataVent `L4-ALT` or coping) stays off until you type `Y` or `ALT`.

## Markdown output
When a takeoff is written in chat or saved as `.md`, use the same order as the spreadsheet:

| Section | Preset | Material / Item · Product | Location/Zone | Basis | Net Qty | Waste % | Gross Qty | Order Qty + Unit | Unit $ | Ext. $ | Technical / HVHZ Note |

End it with the subtotal, tax, total, alternates, exclusions, and **Critical Missing Data for Miami-Dade Permitting**.

## Validation (11/30/2026)
769 NE 74th Rev 2 inputs were run through the template. Result: subtotal $24,929.89 vs Rev 2 $24,565.89 (+$364).
- **+$380:** field TPO and wall-strip TPO round separately (6 + 2 rolls; Rev 2 combined them into 7).
- **−$16:** term bar calc is 58 pieces vs Marc's 60.

Both differences can be overridden per job.

## Known gaps (blank coverage/price on purpose; yellow on Price Book)
- Tile pcs/SQ and trim pcs/LF.
- TileSeal, Citadel PRO, IR-XE, Polystick XFR and HDZ prices.
- #75 base coverage.
- Polyflex SA P net.
- Shingle starter / hip & ridge coverage.
- Insulation adhesive and cover board coverage.
- Drip edge gauge/metal.
- A3–A6 products.

These map to the handoff prompt's Open Items. Fill them on the Price Book as they are confirmed.
