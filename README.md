# Higgsfield AI — Rework Bottleneck
Data Analytics · Project 2 / Task 2

**Synthetic case study.** No internal Higgsfield data was obtained. The bottleneck is a candidate; statistical results are conditional on the simulation and cannot establish real company causality or actual rework rates.

## 1. Public evidence
- [Higgsfield, visual errors and credit policy](https://higgsfield.ai/blog/why-ai-video-generations-fail) (accessed 2026-12-13)
- [Neural Minute, Nov 25 test / Dec 7 update](https://www.neuralminute.com/reviews/higgsfield/) (accessed 2026-12-13)
- [Maitz, Oct 3 test / Nov 2 update](https://maitz.co.il/en/higgsfield-review-tested-results-en/) (accessed 2026-12-13)
- [Deevid Review, Oct 26 test](https://deevidreview.com/blog/higgsfield-review/) (accessed 2026-12-13)

Higgsfield documents paid but visually defective completed clips; Neural Minute reports imperfect prompt matching and a 35-credit 5-second 720p Seedance 2.5 take; Maitz reports rejected attempts and an unsuccessful lateral-motion retry. Deevid Review reports two usable clips out of three on a vendor-provided Ultra plan (small mixed-model test). The last observation supplies a weak scenario baseline of 1/3 rejection; it is not representative. The sources demonstrate that rework exists, not that it is the main system constraint. Accessed December 13, 2026; no public data files were downloaded.

## Bonus: Independently Identified Bottleneck (+2% criterion)
The assignment lists compute capacity, peak-hour waiting, generation unit cost, free-user conversion, first-month churn and content checks for Higgsfield AI. This project instead identifies the **quality-driven rework loop**: a completed video fails client acceptance, so the prompt is revised and generation is repeated. This is distinct from waiting for an initial generation or checking content compliance. The official Higgsfield explanation and the independent tests by Neural Minute and Maitz (plus the small Deevid Review test) provide public evidence of this problem; see Section 1 for links and limitations. Whether rework is the binding operational constraint must still be verified with internal stage-level throughput and queue data. The simulated analysis is a proposed way to investigate it, not proof of the actual bottleneck or eligibility for the bonus.

## 2. Problem and process
B2B marketing clients may spend extra time and credits obtaining acceptable video. Candidate constraint: revision and repeated generation after quality review.

```mermaid
flowchart TD
 A[Client brief] --> B[Prompt and reference] --> C[Generation] --> D[Quality review]
 D -->|Accepted| E[Deliverable]
 D -->|Rejected| F[Rework: revise prompt and rerun]
 F --> C
```

Question: in 2,000 simulated B2B video jobs, October–November 2026, compare first-pass rejection rates by prompt complexity and reference availability, holding model, resolution and duration fixed. Four candidate causes: complex instructions, absent reference, model limitations, inconsistent acceptance criteria. Test the first two.

## 3. Data and hypotheses
See executed `analysis.ipynb`, `data_note.pdf` and `data_dictionary.csv`. Seed 20261213; balanced 2x2 design; per-attempt rejection probability = 1/3 + 0.20*(complex-0.5) - 0.14*(reference-0.5). Geometric attempts capped at five, independent draws conditional on group. Effects and cap are assumptions. Each completed take costs 35 credits. Excludes technical failures and refunds. Raw 2,025 rows; clean 2,000 rows, 15 columns.

H0a: equal rework proportions for complex and simple prompts; H1a: different (expected higher for complex). H0b: equal rework proportions with and without references; H1b: different (expected higher without reference). Pearson chi-square, alpha .05, two-sided. All results reported, including Bonferroni sensitivity.

## 4. Results (synthetic only)
| factor            |   rate_a |   rate_b |   difference_pp |   p_value | decision   |
|:------------------|---------:|---------:|----------------:|----------:|:-----------|
| prompt_complexity |    0.441 |    0.228 |            21.3 | 5.832e-24 | Reject H0  |
| reference_used    |    0.392 |    0.277 |            11.5 | 5.032e-08 | Reject H0  |

Overall first-pass rework: 33.5%; mean extra credits per requested job: 18.55. These are scenario outputs, not company KPIs.

![Scenario comparison](rework_chart.png)

## 5. Theory of Constraints and next step
Identify: collect real stage timings, queues, WIP and acceptance data to verify the constraint. Exploit: test a prompt checklist and reference guidance before rendering. Subordinate: route new generation work according to review capacity. Elevate: if a real bottleneck remains, test quality-assurance tooling or targeted model improvements. Repeat after measurement. Run a randomized 2x2 pilot with business customers, tracking first-pass acceptance, completion time, credits and abandonment. Do not forecast company savings from these simulated p-values.

## Reproduce
Install Python dependencies (`pip install -r requirements.txt`), then run all cells of `analysis.ipynb` in this folder. Alternatively run `python generate_data.py` to recreate raw CSV first. The notebook includes cleaning and statistical outputs. No personal data.
