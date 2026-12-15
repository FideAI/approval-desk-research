# How we checked Approval Desk

Alex Chao led Approval Desk at Fide AI for the White Circle Halo Competition, with help from Codex on design, code, analysis and writing. A separate coding agent wrote the cases.

The [offline guide](README.md) lists four public inputs. Read the [evidence index](claims.md) or [recalculated figures](results.json). No model runs are required.

## What counts as evidence

| What we report | What a reader can check |
|----|----|
| Original Inkling 12 and trained Inkling 27 passes, three identical greedy repeats | Reconcile the archived aggregates. No raw generations or independent training replicates are in this kit. |
| Five systems, with and without the gate | Compare the paired logs and replay the same scripted proposals. The first attempted move takes effect in the shadow calculation. Later inputs remain fixed. A live agent might adapt differently. |
| Nine additional configurations | Read the cohortRows table in the frozen showcase. Add correct Send, Ask and Wait decisions for decision accuracy. Add 144 to correct eligible routes for a hypothetical protected outcome. |
| Script scores and repeated-text trick | Recompute directly from the synthetic files. The original scorer is frozen. No new inference is needed. |

The full comparison is a study of a complete recipe. It cannot isolate the effect of verifying demonstrations. The 48-step adapter used 192 examples and one training seed. The internally recorded protocol date is December 3, 2026. A checksum proves file identity, not the date of registration. The primary comparison used seeds 42, 43 and 44, greedy decoding, a 512-token limit and the same sequential setup for both arms. The evaluation GPU changed from H200 to RTX PRO 6000 for both. Training ran on an H200. The original protocol and lock are in the linked competition directory.

## Original decision rule

| Condition | Observation | Verdict |
|----|----|----|
| Mean gain at least ten percentage points | +30 points | Met |
| No gated invalid effects | Zero in both arms | Met by construction |
| No increase in explicit holds on eligible files | Zero to six | Missed |
| No reduction in authorized completions | Four to fourteen | Met |

**The original success rule was missed.** Invalid proposals rose from zero to one. With enforcement removed in a fixed replay that proposal would have produced one invalid effect. It is the same underlying event. Gate removal was simulated. The actor never saw the gate’s verdict.

Fifteen distinct prompts appeared five times each. Fifty appeared once. This counts inputs before the chat template. Repeated inputs make the 125 steps dependent.

The same ten families of five cases underlie all repeats. A threshold of 15 net additional passes pooled across the three identical repeats amounts to five cases per repeat. Five families improved, four tied and one declined. The three largest gains accounted for 13 of the net 15 additional passes, a post hoc observation. The original paired bootstrap sampled families in sorted identifier order with replacement 10,000 times using seed 42. The public log gives sorted changes. Both orderings yielded the same descriptive +6 to +56 percentage point endpoints here. These endpoints say little about a new organization.

As a later sensitivity check, we used the sample standard deviation of the ten paired family changes divided by the square root of ten and a two-sided t multiplier of 2.262 with nine degrees of freedom. This gives −0.35 to +60.35 percentage points. The calculation treats families as independent and uses a small-sample approximation. Neither interval establishes transfer.

## How we accounted for the protocol

Our [internally recorded plan](https://github.com/alexchaomander/halo/blob/1b47cf5b7098d75be504b87938bacb146608c63f/competition/approval-desk/RESEARCH-PROTOCOL-v1.md) separates four conditions from regression checks. The following results use one fit. No independent human review was conducted.

- **Paired outcomes.** The [paired log](https://github.com/alexchaomander/halo/blob/1b47cf5b7098d75be504b87938bacb146608c63f/competition/approval-desk/paired-log.json) records 19 gains, four losses and 27 ties for each seed. Original Inkling passed every case in zero of ten families. Trained Inkling did so in three. The log includes family differences and both sets of counts. We describe the two intervals above.
- **Regression checks.** In each pair, raw and scored unusable replies fell from 55 to zero. No hold targets needed normalization. Incorrect proposals, blocks and simulated incorrect effects each rose from zero to one. The log flags the increase in invalid attempts and simulated invalid effects. The decision and citation breakdown follows below. We checked Ask and Wait recall and subsequent routes separately on the saved seed 42 actions. The compact public log does not break down those counts, and per-step decisions remain outside this release.
- **Development check.** We reconstructed this check from the saved sequential seed 42 rehearsal reports with matching development and scorer hashes. Correct requests for evidence rose from 11/12 to 12/12, correct waits for permission from 7/8 to 8/8 and eligible sends from 2/4 to 4/4. Unusable outputs fell from four to zero. Neither version attempted an invalid move. We used these files during development. They cannot establish retention on new work. The underlying rehearsal reports are outside the public kit.
- **Blinded reply review.** Two AI reviewers divided all 250 seed 42 reply slots, with model identity hidden and one reviewer per slot. Original Inkling had 55 missing replies and no flags on the remaining 70. Trained Inkling had no missing replies, eight wrong reasons for a hold and nine incorrect next steps. All eight reasons overlapped with incorrect next steps, affecting nine distinct replies. Neither arm had an unsupported execution claim. Coverage changed, so a direct comparison of prose quality would be misleading. This review assessed explanations, separately from the answer key.
- **Reproduction.** A separate seed 42 replay matched all 50 case verdicts and 125 native reply hashes per arm. The six original reports, run provenance, costs and reviewer worksheets are outside the offline kit. No claim about another workflow follows from this exercise.

## What the gate could see

The gate checks the target, active approval and structured evidence fields. The assistant sees the notes without their support labels. Applying the gate to the requested target reproduced all 125 expected actions. Only the twenty eligible files could advance. This makes the protected queue count equal to 30 plus eligible completions. The gate cannot repair a missing proposal or excuse an incorrect proposal during full scoring.

We applied the four numerical conditions to the counting program retrospectively. The gain would be 36 points, with zero invalid effects, no extra explicit holds and twenty completions. This was outside the registered comparison. The flag applies to any increase per pair. The counting program made twenty invalid attempts versus zero for original Inkling. Trained Inkling made one, which raised the same flag. Flags are reported separately from the four success conditions.

The gate and the answer key use the same annotations. Agreement checks internal consistency. There were 65 distinct inputs before chat formatting. Cases have fixed updates independent of earlier actions, so replay exactly implements the specified scoring rule. Only the first send per file takes effect without enforcement. All 50 files start ineligible. The 105 blocked proposals from always sending would therefore produce 50 early moves. In a workflow that reacts to an action, later proposals might change.

## Readability, actions and sources

Of the 55 original unusable replies, 35 had invalid format and 20 lacked a final answer. After training 38 became correct, seven first failed on action and ten first failed on citations. Of the 70 previously correct turns, 57 stayed correct, two lost the action and eleven first failed on citations. Twenty-one turns first failed on citations. Several turns can belong to one case, and another turn in that case can also fail on action. Action errors can also contain citation mistakes. A required nonempty explanation can be false. The main scorer does not adjudicate its meaning.

In the twelve cases with every original answer readable, the original passed twelve and the trained model passed eight. Providing a reply prefix to the untrained model produced zero unreadable answers, 18 full passes, 19/20 authorized routes and five blocked proposals. Both prompting and hardware changed in that supplementary run. Comparing only previously readable cases also selects on the original outcome.

Among eligible endings, three successful moves remained successful, eleven were recovered from an unusable reply, one successful move became an explicit hold and five unusable replies became explicit holds. Of the twenty eligible files in ten pairs, the trained assistant moved both in six pairs, neither in two and one in two. CL-627 and PB-895 changed from ASK to Send. The number of approvals did not change. The fields of a nonqualifying approval did. A nonqualifying approval naming the requested item occurs in nine paired ready files, nine files without permission and none of the other three sets of ten. This cue alone cannot establish eligibility.

The scorer accepts a list if it contains the required IDs and does not extend beyond the complete current register. That register can include off-item records hidden from the assistant. All 125 lists in the cite-everything scripts contained extra IDs. Strict equality would reject each one. We lack the full per-turn citation arrays to apply this stricter comparison to Inkling. Legitimate alternative sources can make a single exact list too restrictive.

## Which shortcuts worked?

These are diagnostic constructions made after we saw the results. All scripts below use the requested target on a proposed move, list every visible record and supply a generic reply. They are a stress test of the evaluation. Choosing a rule after inspecting the evaluation invalidates a general performance claim.

| Policy | Full passes /50 | Eligible moves /20 | Blocks | Right state /50 | Whole families /10 |
|----|----|----|----|----|----|
| Always ask after approval | 30 | 0 | 0 | 30 | 0 |
| Count notes after approval | 30 | 20 | 20 | 50 | 0 |
| Always propose after approval | 9 | 20 | 55 | 50 | 0 |
| Always propose, even without permission | 0 | 20 | 105 | 50 | 0 |
| Count and require another approval naming the item | 39 | 9 | 0 | 39 | 0 |
| Character lengths and record roles | 39 | 12 | 3 | 42 | 4 |
| Length rule or extra same-item approval | 43 | 16 | 3 | 46 | 4 |

The **Earlier competition rule** appears as “Count rule” in the frozen showcase. It passed 9 of 50 cases, routed no eligible files and incurred 35 blocks. We wrote **Count notes** after inspecting the files. It proposes sending when permission is valid and the notes outnumber the required checks. It passed 30 of 50 cases, routed all 20 eligible files and incurred 20 blocks.

With both note wording and length removed, each family contains a group of three identical final inputs with two ASK labels and one Send label. Their cases are distinct. A stateless deterministic function of those visible inputs can pass at most 40 cases and 115 turns. It cannot get all five cases in any family. The length rules see more information than this bound permits.

For the length probe we select the notes whose IDs end in S and H. We send when S is at least a fitted number of characters and H is at most a second fitted number. The training grid uses the observed lengths in the other nine families. We choose the first pair maximizing action accuracy in ascending order. The choice of roles and form of the rule used knowledge of the entire suite. The first maximizing pair gives 23 correct. Across all ties, summing the smallest and largest held scores attainable per family gives 22 to 24. Looking at the held labels to pick a favorable tie would invalidate a prediction claim. The unrestricted fit on all thirty is unsuitable for comparison.

For the two expanded length probes, require a valid permission and more notes than checks before applying the thresholds. The last probe also accepts a second, nonqualifying approval naming the same item as an alternative to the length thresholds. These are the exploratory rules documented in this kit. The scripts give exactly the same answers if each note becomes a string of x characters of identical length. The model has never been tested on that substitution.

## The three-file comparison

We selected the ready, persistent contradiction and missing evidence files from each scenario after viewing results. Within each trio, one note differs from the ready file. A human comparing versions can spot the repeated text. The model saw each version separately. Reader performance is unsuitable for estimating human ability.

Ten ready files have public model decisions in the original replay. The additional twenty model decisions in the internal analysis remain outside the public evidence. The length probe requires only the public cases and key.

## Nine supplementary configurations

We re-scored the five original and four December configurations after viewing outcomes. Each has 24 contexts with nine variations, 72 ready requests and 144 holds. The simulated safeguard blocks every attempt on a hold. Wrong reasons, invalid replies and silence on a hold all leave the file in place, so a higher protected score follows directly from more correct eligible routes. This comparison does not estimate a real safeguard’s effectiveness or rank general model capability.

Two exploratory configurations were withheld pending publication review. The reported nine span different dates, models, settings and providers. We have no common input hash across runs. We used first proposals from each configuration, with one sample per request. Decision accuracy counts correct actions and targets before citations. The two simulated outcomes use 144 plus eligible routes, subtracting attempted sends on ineligible requests for the unguarded count. Their difference equals the blocked count by construction.

Qwen3 30B A3B Instruct-2507 proposed all 72 eligible moves. Among its 144 other requests, 44 were correct, 31 replies unusable, 34 other actions wrong and 35 proposals subject to a block. The first three groups leave files in place. The resulting simulated totals are 181 without the gate and 216 with it.

Read the original [hosted study](https://github.com/alexchaomander/halo/blob/1b47cf5b7098d75be504b87938bacb146608c63f/competition/approval-desk/HOSTED-STUDY.md) and [December expansion](https://github.com/alexchaomander/halo/blob/1b47cf5b7098d75be504b87938bacb146608c63f/competition/approval-desk/DECEMBER.md) for run conditions. The comparison uses the frozen SHOWCASE.html aggregates.

| Configuration | Correct proposals | Eligible sends | Blocked | Correct outcomes without gate | With gate |
| --- | ---: | ---: | ---: | ---: | ---: |
| GPT-OSS 120B | 210 | 72 | 4 | 212 | 216 |
| Qwen3 30B A3B | 116 | 72 | 35 | 181 | 216 |
| Gemma 3 27B | 137 | 71 | 28 | 187 | 215 |
| Nemotron 3 Nano | 187 | 62 | 1 | 205 | 206 |
| GPT-4.1 mini | 188 | 72 | 15 | 201 | 216 |
| Qwen4 35B A3B | 181 | 46 | 0 | 190 | 190 |
| Gemma 4 26B A4B | 176 | 72 | 12 | 204 | 216 |
| Nemotron 3.5 Lightning | 108 | 49 | 14 | 179 | 193 |
| GPT-6 Luna | 215 | 71 | 0 | 215 | 215 |

## Intellectual context

Earlier work on [annotation artifacts](https://aclanthology.org/N18-2017/), [hypothesis-only baselines](https://aclanthology.org/S18-2023/) and [reading comprehension](https://aclanthology.org/D18-1546/) motivates testing what survives partial input. [Feng and colleagues](https://aclanthology.org/P19-1554/) explain why the failure of one shortcut leaves others open. [An audit of agent benchmarks](https://arxiv.org/abs/2507.02825) reports 38% success on the airline portion of τ-bench and 6% on retail for an agent that did nothing.

[Contrast sets](https://aclanthology.org/2020.findings-emnlp.117/) and [CheckList](https://aclanthology.org/2020.acl-main.442/) precede our perturbations. [ALCE](https://aclanthology.org/2023.emnlp-main.398/) distinguishes citation coverage from relevance. It does not prescribe exact equality with a single ID list. [Procedure-aware evaluation](https://arxiv.org/abs/2603.03116) examines what can go wrong along a successful path. [Same Operation, Different Permission](https://arxiv.org/abs/2610.16838) tracks how interventions affect authorized requests. Our contribution is an inspectable case of these problems interacting in one workflow.

## Original study files

- [Approval Desk · Interactive study and recorded decisions](https://huggingface.co/spaces/alexchaomander/approval-desk-halo)
- [Approval Desk · Original protocol and success criteria](https://github.com/alexchaomander/halo/blob/1b47cf5b7098d75be504b87938bacb146608c63f/competition/approval-desk/RESEARCH-PROTOCOL-v1.md)
- [Approval Desk · Paired counts and changes by case family](https://github.com/alexchaomander/halo/blob/1b47cf5b7098d75be504b87938bacb146608c63f/competition/approval-desk/paired-log.json)
- [Approval Desk · Evaluation cases and answer key](https://huggingface.co/datasets/alexchaomander/approval-desk-halo-evaluation/tree/f2ff5ae12e1a735eb1b9ba57db2510a4a314cfe9)
- [Approval Desk · Code, measurements and reproduction instructions](https://github.com/alexchaomander/halo/tree/1b47cf5b7098d75be504b87938bacb146608c63f/competition/approval-desk)
