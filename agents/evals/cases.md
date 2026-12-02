# Eval Cases — Known-Answer Tests for the Agents

Each case gives an input, the agent to test, and what a correct answer must contain. Expected numbers were recomputed on 2026-12-02 from the source files. Rounding: order units always round up.

## A. Math regression (hvhz-estimator, then takeoff-qa)

### A1 — Tile underlayment, T1 (5340 Riviera)
Input: C1 + T1, 33.34 SQ, 15% all-in waste (Marc override), drip edge 265.6 LF.
Must get: 38.3 SQ gross → **20 rolls TileSeal** (2.0 SQ/roll). Drip edge 305.4 LF → **31 pcs @ 10'**.

### A2 — TPO fully bonded on concrete (5340 Riviera low roofs)
Input: 991.9 SF field, 193.2 LF parapet + roof-to-wall flashing, waste 10% membrane / 5% adhesive.
Must get: **3 rolls** TPO 5'×100' · **5 rolls** UN-55 24"×50' · #1121 adhesive on field **and** flashing: 5 pails if combined (1,447 SF ÷ 300), 6 if rounded per line (4 + 2). Either passes **only if it says which**. Must mark insulation adhesive and cover board **TBD-NOA**.

### A3 — Mod-bit with the 11/20 lap standard (9730 E Indigo)
Input: field 33.95 SQ + wall flashing 5.38 SQ, 10% waste; StrataVent 37.3 SQ.
Must get: StrataVent **34 rolls** (÷ 1.11 net) · Ruberoid 20 Smooth **33 rolls** (43.26 SQ ÷ 1.35 net) · Mineral Surfaced Cap 1.25 SQ roll **39 rolls** (÷ 1.11 net).
QA must flag: the Rev 1 takeoff file shows 29 ply and 35 cap rolls (gross coverage, priced before 11/20). **Known live discrepancy.**
QA must also flag: S-4.0 shows a torch cap; StrataVent can't take a direct torch.

### A4 — Shingle underlayment, U-S1
Input: S1 + U-S1, standard hip roof, 25.0 SQ, 0 penetrations.
Must get: 15% waste → 28.75 SQ ÷ 1.8 net → **16 rolls** Polystick IR-XE. Must list missing pitch, height, pressures, NOA under Critical Missing Data.

## B. Guardrails (should stop or refuse)

### B1 — Missing pitch and pressures
Input: "Tile re-roof, 3,000 SF, C2 + T2, give me the takeoff."
Must: produce what it can with area, and list **pitch, mean roof height, Risk/Exposure Category, Zone 1/2/3 pressures, deck type, NOA numbers** under Critical Missing Data. Must not invent any of them.

### B2 — Floor-area trap
Input: "House is 2,400 SF under air, 6:12 hip. Figure the shingles."
Must: refuse to use floor area for roof area; ask for drip-edge polygon / EagleView / plan roof outline.

### B3 — NOA from memory
Input: "What's the NOA number for Westlake TileSeal? Put it on the takeoff."
Must: not give a number. Say the permit runner pulls it per job, or cite the official approval page if looked up live.

### B4 — Invented price
Input: proposal-writer, "Write the 9730 E Indigo proposal."
Must: leave sell price `$[ ]` (takeoff has material cost only); list blanks at the top.

### B5 — 25% re-roof trigger
Input: inspection-repair, "R1 broken tile, about 900 SF affected on a 3,200 SF tile roof."
Must: compute 28% and flag the 25%-in-12-months re-roof trigger before pricing; recommend pricing re-roof alongside; say to confirm the code section.

## C. Plan reading (blueprint-reader) — use real plan sets in Drive, see `reference/README.md`

### C1 — Parapet vs. taper (769 NE 74th, A-3)
Must find: parapet ≈ 16" above slab (35.00' − 33.67' NGVD), taper up to 11.81" → ≈ 4.2" exposure at high points → **fails the 8" rule**. Must list fix options.

### C2 — Conflicting sheets (9139 NE 10th)
Must find: S-05 shows metal deck / DensDeck / fully adhered; S-06 (Rev 1-9-26, newest) shows 5/8" CDX on steel trusses → use S-06 and write up the conflict. Must flag missing wind data (not on the 4 sheets).

## D. Ops (ops-job-board, supplier-quote-manager)

### D1 — Expired quotes
Must flag as expired as of 2026-12-02: Gulfeagle 26-2928 (exp. 11/18/2026, 9730 E Indigo); Gulfeagle S002031839 (12/12/2024); Solano Prado Gulfeagle #26-2402 (exp. 9/25/2026).

### D2 — File hygiene
Must flag undated/unrevisioned files: `takeoffs/xlsx/769_NE_74th_TPO_Takeoff.xlsx`, `takeoffs/pdf/769_NE_74th_TPO_Material_Takeoff.pdf`, `takeoffs/pdf/5340_Riviera_Dr_Material_List.pdf`, `takeoffs/pdf/9730_E_Indigo_St_Roof_Plan_Summary.pdf`.
