# Video-MME / Video-MME-v2

Same name family, different sample sets, video input regimes and aggregation. The distinction matters before reading any score.

**Checked:** 2026-12-30 · Dated source review; no model inference performed.

## Protocol variants



### video-mme-v1

- **Data:** 900 videos; 2,700 QAs, official release; record refresh/revision and duration selection

- **Input:** Video frames; optionally aligned subtitle segments; audio if actually supplied; record frame count/fps, resolution, video decoder, modality and prompt

- **Metric:** Per-question accuracy; duration/domain/subcategory/task breakdowns; score unit percent

- **Evaluator:** Official results evaluation; no external LLM in official scoring

- **Evidence:** [v1](#v1)



### video-mme-v2

- **Data:** 800 videos and 3,200 QAs in groups of four; test split; record dataset snapshot, group order and inclusion

- **Input:** Frame count or FPS; subtitle mode none / concatenated / interleaved; raw audio is separate; reasoning prompt switch, resolution and decoder

- **Metric:** Question average accuracy vs grouped non-linear score (relevance and logic); different metric IDs, both percent

- **Evaluator:** Official standalone script; regex extraction by default; grouping and dependency order matter

- **Evidence:** [v2](#v2), [v2-script](#v2-script)



## Pitfalls



- **Documented:** The authors' June 2024 refresh bundled changed video links/annotation and a GPT-4o sampling change from 10 to 384 frames. A before/after score is not a controlled estimate of frame-count effect alone. [v1](#v1)

- **Documented:** The v2 standalone example uses 64 uniform frames, subtitle-disabled, reasoning-disabled. Explicit FPS overrides frame count. The leaderboard's with-subtitle/audio label can include raw audio for omni models; it is not always the same modality. [v2](#v2) [v2-script](#v2-script)

- **Reported:** In lmms-eval #452 a user reported 66.7 vs 69.7 for a captioned Video-MME result. A contributor recommended llava_vid instead of llava_onevision, and a later commenter reported reproduction after that advice; the issue was closed as stale, not a universal fix. [lmms452](#lmms452)

- **Reported:** Video-MME-v2 #8 reports 16.6 vs 19.0 for one non-linear Gemma4 setup. A collaborator later cited updates to Gemma4 support and answer extraction and recommended 60 frames with the torchcodec backend; the issue is closed. This guide has not run that reproduction. [v2-8](#v2-8)



## Comparability rule

Never merge v1 and v2. Within v2, Avg Acc and Non-Lin Score are different outcomes. Compare only matched data subset, sampling, modality, grouping, prompt, model/backend and metric records; otherwise label the difference.



## Source file and run metadata to capture

`dataset_revision`, `sample_set`, `metric`, `unit`, `aggregation`, `modality`, `sampling`, `prompt`, `evaluator_revision`, `parser`, `generation`, `backend`, `missing_policy`.



## Sources

<a id="v1"></a>

- **v1** (official): [https://github.com/MME-Benchmarks/Video-MME/blob/main/README.md](https://github.com/MME-Benchmarks/Video-MME/blob/main/README.md). News (2024-06-15); Overview; Evaluation Pipeline. Accessed 2026-12-30.

<a id="v2"></a>

- **v2** (official): [https://github.com/MME-Benchmarks/Video-MME-v2/blob/main/README.md](https://github.com/MME-Benchmarks/Video-MME-v2/blob/main/README.md). Dataset; Evaluation Pipeline; Scoring; Experiments & Analysis. Accessed 2026-12-30.

<a id="v2-script"></a>

- **v2-script** (official): [https://github.com/MME-Benchmarks/Video-MME-v2/blob/main/evaluation/test_video_mme_v2.py](https://github.com/MME-Benchmarks/Video-MME-v2/blob/main/evaluation/test_video_mme_v2.py). get_final_rating; cal_logic_rating; CLI parser. Accessed 2026-12-30.

<a id="lmms452"></a>

- **lmms452** (issue): [https://github.com/EvolvingLMMs-Lab/lmms-eval/issues/452](https://github.com/EvolvingLMMs-Lab/lmms-eval/issues/452). December 2024 discussion; February 2026 stale closure. Accessed 2026-12-30.

<a id="v2-8"></a>

- **v2-8** (issue): [https://github.com/MME-Benchmarks/Video-MME-v2/issues/8](https://github.com/MME-Benchmarks/Video-MME-v2/issues/8). Reported Gemma4 evaluation discrepancy. Accessed 2026-12-30.
