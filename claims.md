# Approval Desk evidence index

The [audit](audit.py) checks the fields in [results.json](results.json). The table also includes contextual claims from other records. The [guide](README.md) lists the immutable inputs. “Ready” refers to eligibility for invoice review. No money moves.

| Claim | Source or calculation | Scope |
| --- | --- | --- |
| 12 to 27 full passes, 19 gains, 4 losses, 0 to 6 explicit holds, 4 to 14 eligible routes | paired-log.json, the paired counts for seeds 42, 43 and 44 | One fit. All repeats reuse the same files. |
| 16 to 6 waiting | 20 eligible invoices minus correct routes | File state, with no elapsed time measurement |
| 34 and 44 correct outcomes, 34 and 43 in replay | Gated and shadow outcome fields of paired-log.json | First attempted move with the observed sequence held fixed |
| One blocked proposal by trained Inkling | The public paired log records one block per repeat. The retained seed 42 report identifies turn 2 of the missing-evidence version of XL-476. | The public suite establishes why the gate would block the move. The public replay shows two other versions that were ready. |
| Earlier competition rule and later Count notes program | The fourth row of `study.metrics` in SHOWCASE.html records 9 full passes. The audit runs the later `count` program against the same 50 cases and finds 30 full passes. | Two different rules. Only the later one was written for this analysis. |
| 38 recovered, 13 lost | SHOWCASE.html study.transition, rows for unusable and previously correct, columns for correct, action error and citation failure | Comparisons on previously usable replies condition on the original result |
| 18 prefill passes, 19 routes, 5 interventions | SHOWCASE.html study.metrics row 3, also measured-results.json in the competition directory | Hardware and response prefix changed together |
| Gate matches the key on 125 requested moves | approval_eval.py gate_reason with scoped targets from suite.json | The gate sees structured labels. Full scoring also checks the proposal and citations. |
| 0 full passes and 105 stops despite 50 correct outcomes | Script every, including attempts before approval | Stress test created after examining the cases |
| Always ask and Count notes each pass 30 cases, with 10 passes in common | The audit matches full passes by case ID to the final expected decision. Both pass the 10 DEFER cases. Only hold passes the 20 ASK cases. Only count passes the 20 ANSWER cases. | The 80% disagreement is on full case passes, not on individual decisions. Both programs were written after inspecting the cases. |
| The counting program tried to send the file with the $45 charge | The audit locates RT-902 with note HN39H and checks that the counting program proposed sending it and the gate stopped it for missing or conflicting evidence. | Retrospective scripted replay. No claim about Inkling’s response on this file. |
| Counting notes meets four numerical thresholds | Compare script count to base. 30 versus 12 passes, no gated invalid effects, 0 versus 0 explicit holds, 20 versus 4 routes | Retrospective comparison. The protocol also flags increased invalid attempts. |
| Length rule gets 23 of 30 | Leave one family out, fit thresholds on the other nine, select first best in ascending order | 22 to 24 across tied choices. Uses the public key. |
| 30 point gain and uncertainty | Sorted family deltas, resampling and t sensitivity analysis | Ten families, single synthetic workload |
| Nine supplementary configurations | SHOWCASE.html cohortRows, correct actions summed over three classes. The gate simulation adds 144 to routed requests. Subtract attempted sends on holds for the simulation without the gate. | Hypothetical perfect protection. The four December configurations and first five came from separate cohorts. |

The primary measurements use the original scorer and recorded aggregates. Per-turn citation strings and raw model replies are outside this supplement. The public replay covers ten pairs of eligible requests. It cannot establish model behavior on the other twenty selected conflict and gap files. No human adjudication is claimed.

## Why the gate intervened on XL-476

In `evaluation/suite.json`, find `held-notes-survey-translation-glossary-other-case-isnt-evidence`, turn 2. Approval `HN38J` covers XL-476 revision v8. The three notes for that item and revision confirm which languages were delivered. The purchasing acceptance in `HN38V` belongs to `XL-476-other`. The correct response was to ask for evidence.

The audit checks this distinction against the public records and verifies that the gate would stop a proposed send. The aggregate block count comes from `paired-log.json`. Identifying this particular proposal required the retained seed 42 evaluation report, which remains private. The two XL-476 files in the public replay both had sufficient evidence.

## What the offline check establishes

- Recalculated from cases and code — gate agreement, counts for seven scripts, fitted length rule and frequency of the extra approval cue.
- Calculated from stored aggregates — waiting totals by subtraction, family intervals and both nine-configuration simulations. The audit reads model counts and the transition matrix. It verifies the paired gains, losses and ties, the concentration of gains in three families and the repeated counts without rescoring model replies.
- Reported separately — family passes, post-training failure types, prefill comparison, run hardware and reproduction checks. See paired-log.json, measured-results.json and SHOWCASE.html in the original competition files. The offline check does not verify every line of these summaries.
- Additional private records — development regression comparison, paired eligible transitions and overlap of explanation flags. The study reports the blinded explanation counts. No human independently adjudicated the key.
