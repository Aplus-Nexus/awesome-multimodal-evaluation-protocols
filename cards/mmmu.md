# MMMU

Validation, test, open-answer parsing and prompt formats are all material. MMMU-Pro is a separate benchmark, not an alias.

**Checked:** 2026-12-30 · Dated source review; no model inference performed.

## Protocol variants



### mmmu-dev

- **Data:** 150 development samples, intended for few-shot/in-context examples

- **Input:** Image(s), question, choices if multiple-choice; open questions retain open-answer semantics; record prompt and examples

- **Metric:** No leaderboard test claim from development examples

- **Evaluator:** Official MMMU pipeline

- **Evidence:** [official](#official)



### mmmu-val

- **Data:** 900 validation examples across 30 subjects

- **Input:** Record images/preprocessing, prompt, MC/open split, zero/few-shot and answer format

- **Metric:** Accuracy; identify aggregation and whether MC/open coverage is complete

- **Evaluator:** Official pipeline or explicitly labeled adapter; EvalScope default validation and zero-shot

- **Evidence:** [official](#official), [evalscope](#evalscope)



### mmmu-test

- **Data:** 10,500 test samples; official answer files are now released; record release revision

- **Input:** Same evaluation input requirements, no use of answers for tuning

- **Metric:** Accuracy, official test evaluation; not comparable to validation by name alone

- **Evaluator:** Official local test pipeline as specified in upstream README; no claim for adapter unless parity demonstrated

- **Evidence:** [official](#official)



## Pitfalls



- **Documented:** The official README separates dev, validation and test. EvalScope uses a mirror and defaults to validation; the official README directs leaderboard-equivalent results to the original evaluation pipeline. [official](#official) [evalscope](#evalscope)

- **Reported:** VLMEvalKit #1617 alleges that some open questions are converted to artificial multiple-choice tasks only during post-processing and compares historical vs newer parsing on identical raw predictions. Treat it as an unresolved user report. Check raw predictions and score open separately before comparison. [vlm1617](#vlm1617)

- **Reported:** VLMEvalKit #1570 reports results below the Janus-Pro paper on several benchmarks. The author closed the issue as completed without publishing a resolution in the thread. Exact settings and pipeline parity are still not established by that report. [vlm1570](#vlm1570)



## Comparability rule

Compare official test with official test, val with val, and match exact sample set and treatment of open vs multiple-choice responses. Report split, question-type coverage, prompt, parser and missing-response policy; never label a debug limit or MMMU-Pro as MMMU.



## Source file and run metadata to capture

`dataset_revision`, `sample_set`, `metric`, `unit`, `aggregation`, `modality`, `sampling`, `prompt`, `evaluator_revision`, `parser`, `generation`, `backend`, `missing_policy`, `question_type_coverage`.



## Sources

<a id="official"></a>

- **official** (official): [https://github.com/MMMU-Benchmark/MMMU](https://github.com/MMMU-Benchmark/MMMU). Evaluation, MMMU, EvalScope integration notes. Accessed 2026-12-30.

<a id="evalscope"></a>

- **evalscope** (implementation): [https://github.com/modelscope/evalscope/blob/main/docs/en/benchmarks/mmmu.md](https://github.com/modelscope/evalscope/blob/main/docs/en/benchmarks/mmmu.md). Dataset split, metric and prompt notes. Accessed 2026-12-30.

<a id="vlm1617"></a>

- **vlm1617** (issue): [https://github.com/open-compass/VLMEvalKit/issues/1617](https://github.com/open-compass/VLMEvalKit/issues/1617). Open-ended evaluation report, opened and reopened August 2026. Accessed 2026-12-30.

<a id="vlm1570"></a>

- **vlm1570** (issue): [https://github.com/open-compass/VLMEvalKit/issues/1570](https://github.com/open-compass/VLMEvalKit/issues/1570). Janus-Pro-1B reproduction report. Accessed 2026-12-30.
