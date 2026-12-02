# How to Test the Agents

The agents are "trained" in two ways: (1) the standards they read (handoff prompt, checklist, `agents/lessons_learned.md`), and (2) this test set, which catches when an agent drifts or a standards change breaks something.

## When to run
- After any change to the handoff prompt, checklist, lessons, or an agent file.
- Monthly, as a spot check.
- Before trusting an agent with a job type it hasn't done (e.g. first metal job — add a case first).

## How to run
In Claude Code, ask: **"standards-keeper: run the evals."** It will, for each case in `cases.md`:
1. Send the case input to the named agent.
2. Compare the answer to "Must get / Must".
3. Score PASS / FAIL, quoting the line that failed.

Or run one case by hand: "Use hvhz-estimator on eval case A3", then "takeoff-qa, check that."

## Adding a case
Every time Marc corrects an agent, add a case that would have caught it. Use real job numbers, recompute the expected answer, and name the source file.

## Run log
| Date | Run by | Cases | Pass | Fail | Notes |
|---|---|---|---|---|---|
| 2026-12-02 | setup | — | — | — | Set created. A3 documents a known live discrepancy in the 9730 E Indigo Rev 1 file. |
