# MME (original perception/cognition)

A score of 1,400 is not 1,400% accuracy. The metric rewards both per-question correctness and consistent paired answers.

**Checked:** 2026-12-30 · Dated source review; no model inference performed.

## Protocol variants



### mme-original

- **Data:** 14 subtasks: 10 perception, 4 cognition; paired yes/no questions per image, same revision and subset

- **Input:** Images and binary questions. Record resize/preprocessing, exact model chat template, system/prompt suffix, parser/judge and decoding

- **Metric:** Subtask score = 100 × (question accuracy + image-pair joint correctness), max 200. Perception max 2,000; cognition max 800; if summed, total max 2,800 points

- **Evaluator:** Keep image pairs intact and preserve official question lists and scorer behavior

- **Evidence:** [paper](#paper)



## Pitfalls



- **Documented:** Original paper separates ordinary correctness and joint correctness of both answers. Do not replace with one global accuracy or shuffle/drop one member of a pair. [paper](#paper)

- **Reported:** VLMEvalKit #523 reports 1,497 vs 1,362 MME perception points for LLaVA-v1.5-7B at 027e38c and 69b7b5e. Later comments report counting-answer format problems. This is an issue report, not a controlled replication. A related proposed PR changes conversation templates; it was open when checked. [vlm523](#vlm523) [vlm1424](#vlm1424)

- **Documented:** VLMEvalKit supports model-specific prompts; its quickstart describes optional judge extraction vs exact matching. Record which path actually ran instead of assuming all scores use the same parser. [vlmquick](#vlmquick)



## Comparability rule

Match original benchmark revision, full paired sample coverage, metric unit and subtask scope. Distinguish total/perception/cognition; do not collapse MME-RealWorld or other MME-family datasets into the original.



## Source file and run metadata to capture

`dataset_revision`, `sample_set`, `metric`, `unit`, `aggregation`, `modality`, `sampling`, `prompt`, `evaluator_revision`, `parser`, `generation`, `backend`, `missing_policy`, `pairing`.



## Sources

<a id="paper"></a>

- **paper** (official): [https://arxiv.org/html/2306.13394v5](https://arxiv.org/html/2306.13394v5). Section 2.1, 2.2; Figure 2; arXiv v5. Accessed 2026-12-30.

<a id="vlm523"></a>

- **vlm523** (issue): [https://github.com/open-compass/VLMEvalKit/issues/523](https://github.com/open-compass/VLMEvalKit/issues/523). Original comparison and comments; linked PR #1424. Accessed 2026-12-30.

<a id="vlm1424"></a>

- **vlm1424** (issue): [https://github.com/open-compass/VLMEvalKit/pull/1424](https://github.com/open-compass/VLMEvalKit/pull/1424). Proposed LLaVA conversation template change, open at checked snapshot. Accessed 2026-12-30.

<a id="vlmquick"></a>

- **vlmquick** (implementation): [https://github.com/open-compass/VLMEvalKit/blob/main/docs/en/Quickstart.md](https://github.com/open-compass/VLMEvalKit/blob/main/docs/en/Quickstart.md). Prompt and optional judge extraction behavior. Accessed 2026-12-30.
